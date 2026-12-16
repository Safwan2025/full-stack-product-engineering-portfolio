"""Extract the original GSC emblem from a published company image; never redraw it."""
from pathlib import Path
import io, urllib.request
import fitz
from PIL import Image, ImageChops, ImageDraw

D = Path(__file__).resolve().parent
OUT = D / 'logos' / 'gsc.png'
BROCHURE = 'https://gulf-scientific.com/wp-content/uploads/2018/01/GSC-Training-Guide-2018-1.pdf'
PRESS_LOGO = 'https://static.zawya.com/view/acePublic/alias/contentid/MTlkNjE5YzctMjI2My00/0/gsc-logo_1708321546-jpg.webp'

def fetch(url, limit=35_000_000):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0', 'Accept':'*/*'})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read(limit+1)
    if not 100 < len(data) <= limit:
        raise ValueError('Unexpected source size')
    return data

def blue_symbol(im):
    im = im.convert('RGB')
    # The published GSC emblem is a blue flask containing a gray central element.
    # Only pixels from the source image are used. Select its blue bounds.
    p = im.load(); xs=[]; ys=[]
    for y in range(im.height):
        for x in range(im.width):
            r,g,b=p[x,y]
            if r < 100 and b > r+35 and g > r+15 and b >= g:
                xs.append(x); ys.append(y)
    if len(xs) < 100:
        raise ValueError('Blue flask not detected')
    box=(max(0,min(xs)-3),max(0,min(ys)-3),min(im.width,max(xs)+4),min(im.height,max(ys)+4))
    cropped=im.crop(box)
    if not .40 < cropped.width/cropped.height < .95:
        raise ValueError('Unexpected emblem aspect ratio')
    return cropped

def from_brochure():
    raw=fetch(BROCHURE)
    if not raw.startswith(b'%PDF'): raise ValueError('Not a PDF')
    with fitz.open(stream=raw, filetype='pdf') as doc:
        pg=doc[0]; r=pg.rect
        # Crop from the verified cover: x=255..346 of 840, y=92..235 of 1191.
        clip=fitz.Rect(r.x0+r.width*255/840,r.y0+r.height*92/1191,r.x0+r.width*346/840,r.y0+r.height*235/1191)
        pix=pg.get_pixmap(matrix=fitz.Matrix(7,7),clip=clip,alpha=False)
        return blue_symbol(Image.open(io.BytesIO(pix.tobytes('png'))))

def from_press():
    img=Image.open(io.BytesIO(fetch(PRESS_LOGO))).convert('RGB')
    return blue_symbol(img)

for fn, source in [(from_brochure,BROCHURE),(from_press,PRESS_LOGO)]:
    try:
        image=fn(); break
    except Exception as e:
        print(f'Source failed: {source}: {e}',flush=True)
else:
    raise SystemExit('No verified original GSC emblem could be fetched. Stop rather than publish an incorrect mark.')
image.thumbnail((350,350),Image.Resampling.LANCZOS)
canvas=Image.new('RGBA',(450,450),'white')
canvas.paste(image,((450-image.width)//2,(450-image.height)//2))
mask=Image.new('L',(450,450),0);ImageDraw.Draw(mask).ellipse((1,1,448,448),fill=255)
canvas.putalpha(mask)
OUT.parent.mkdir(exist_ok=True)
canvas.save(OUT,optimize=True)
print(f'GSC original logo cached from {source}: {OUT.stat().st_size} bytes; {image.size}')
