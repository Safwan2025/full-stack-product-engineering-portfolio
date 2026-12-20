# Arabic Speech Studio | Applied AI & Research Engineering

## Portfolio navigation

[Interactive CV](https://safwan2025.github.io/full-stack-product-engineering-portfolio/ai/cv/) · [Applied AI & Arabic Speech Studio](https://safwan2025.github.io/full-stack-product-engineering-portfolio/ai/) · [Full-stack Engineering](https://safwan2025.github.io/full-stack-product-engineering-portfolio/) · [Developer Advocate Portfolio](https://safwan2025.github.io/developer-advocate-portfolio/)

## MASAR Tutor · Applied AI for education

I built a bilingual learning platform that links Arabic and English answers to the exact lesson section. Learners get progressively stronger hints. Instructors review generated quizzes before publication.

Hybrid retrieval combines BM25 and pgvector. On a 386-case regression suite, retrieval recall@5 reached 98.3% on 300 course questions. Citation validity was 96.3% across 297 answers.

**FastAPI · Next.js · TypeScript · PostgreSQL · Docker**

[Live demo](https://tutor.masar-next.de) · [Help Center](https://tutor.masar-next.de/help) · [Evaluation results](https://masar-tutor-api.vercel.app/public/evaluation)


**Safwan Kher Allah — Software Engineering Portfolio**

[Open the live studio](https://safwan2025.github.io/full-stack-product-engineering-portfolio/ai/) · [GitHub profile](https://github.com/Safwan2025) · [LinkedIn](https://www.linkedin.com/in/safwan-kherallah)

A browser-based, Arabic-first engineering demonstrator for live speech recognition, local pretrained model inference and reproducible transcript evaluation. Built for a technical reviewer who wants to inspect the code, not just watch a demo.

> Portfolio demonstration assembled with AI-assisted development. The browser recognition service and Whisper are third-party technologies; this project integrates and evaluates them, rather than claiming to train a new ASR model or publish validated research results. The example text pairs are illustrative, not corpus-level benchmarks.

## 1. Try it in three minutes

1. Open the live studio in a current desktop Chrome browser over HTTPS.
2. Select an Arabic language locale, click **Start microphone**, allow microphone access, and speak naturally.
3. Observe interim text, finalized text, waveform, frequency spectrum and segment arrival times.
4. Stop the recognition session. Copy or export its final transcript (TXT or JSON).
5. Click **Evaluate transcript**. Replace the reference with the exact words you spoke. Inspect the WER, CER and word-level alignment, with and without optional normalization.
6. Open **Research mode**. Record a short sample (maximum 30 seconds) or select a supported audio file (maximum 20 MB and 60 seconds). Listen to it with the audio preview.
7. Click **Run Whisper**. The first run downloads the pretrained model and runtime. Subsequent runs reuse the loaded pipeline in the same page. Inspect inference duration and real-time factor.
8. Send its transcript to the evaluation lab. Export the evaluation JSON if you want to compare runs offline.

If microphone permission is denied or live recognition is unsupported, the text evaluation lab works without audio. Local inference may also work, depending on browser, audio decoding, network access for model downloads and memory. Use the illustrative presets to explore the evaluation logic without any microphone or model download.

## 2. Run locally

Requirements: a modern browser, Python 3 (for a local static server), and Node.js 20+ (for tests). No API key, backend account or package installation is required for the static page and evaluation tests.

```bash
git clone https://github.com/Safwan2025/full-stack-product-engineering-portfolio.git
cd full-stack-product-engineering-portfolio
python3 -m http.server 8080
```

Open http://localhost:8080/ai/ . On Windows, use `py -m http.server 8080` if needed. A secure context (HTTPS or localhost) is required for microphone features. Do not rely on opening index.html through a file:// URL.

```bash
node --test ai/evaluation.test.cjs
```

To stop the server, press Ctrl+C in the terminal.

## 3. Source map

| File | Responsibility |
|---|---|
| [index.html](./index.html) | Responsive UI, live recognition controller, Web Audio visualizations, local audio recording, Whisper pipeline, exports and integration |
| [evaluation.js](./evaluation.js) | Pure functions: normalization, tokenization, dynamic-programming alignment, WER/CER |
| [evaluation-ui.js](./evaluation-ui.js) | Scenarios, input state, error visualization, transcript import and evaluation export |
| [evaluation.test.cjs](./evaluation.test.cjs) | Reproducible unit tests for the evaluation engine |
| [Pages workflow](../.github/workflows/pages.yml) | Deployment of static files to GitHub Pages |

The project deliberately keeps the pure evaluation code separate from DOM and microphone code so its behavior can be tested independently. The speech controller currently remains inline in index.html to keep the static demo self-contained; further modularization is a possible next step.

## 4. Architecture

```mermaid
flowchart TD
  A[User microphone] --> B[Browser SpeechRecognition]
  A --> C[Web Audio analyser]
  C --> D[Waveform and frequency spectrum]
  B --> E[Interim and finalized text]
  F[Recorded sample or audio file] --> G[Decode and resample to 16 kHz mono]
  G --> H[Whisper Tiny multilingual ONNX / WASM]
  H --> I[Local transcript and measured inference time]
  E --> J[Editable hypothesis]
  I --> J
  K[User-provided reference] --> L[Normalization and tokenization]
  J --> L
  L --> M[Levenshtein alignment]
  M --> N[WER / CER and error breakdown]
  N --> O[Evaluation JSON export]
```

The two recognition paths are independent. Live mode uses the browser provider; it is not streaming Whisper. The local mode performs inference on a bounded audio clip. The waveform visualizes a separate microphone stream and is not the internal signal of the browser ASR service.

## 5. Implementation walkthrough — step by step

This is a walkthrough of the implemented design and code, not a reconstruction of a personal coding diary.

### Step 1 — Define the user interface and state

The HTML declares the microphone controls, language selector, transcript container, session statistics, local research controls, and evaluation lab. CSS implements a responsive studio with separate input and output panes. Native controls, labels, focus indicators, right-to-left or automatic text direction, and status regions support keyboard and Arabic-language interaction.

The controller holds the session in memory: recognition object, active/starting flags, a session token, finalized segments, partial text, a set of finalized indices, and references to microphone and audio resources. `controls()` disables incompatible actions during active recognition, recording or model inference.

### Step 2 — Start real live speech recognition

In `begin()`, detect the standard or prefixed browser interface:

```js
const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
const rec = new SR();
rec.lang = lang.value;
rec.continuous = true;
rec.interimResults = true;
rec.maxAlternatives = 1;
```

Set event handlers before calling `rec.start()`. The selected locale is a request to the browser provider, not a promise of dialect-specific performance. Some implementations stop automatically even in continuous mode.

### Step 3 — Process interim and final results

Recognition events can include previously returned results. Rebuild interim text from the current result list and append each final result only once per session using the result index. This prevents duplicate finalized text. `render()` uses text nodes and textContent rather than injecting recognition output as HTML.

Track the elapsed time using performance.now(). Record the arrival time of each final segment and first observed recognition result. These are client-observed timings, not word-aligned audio timestamps or model-only inference latency. Starting a new recognition session clears the previous live transcript; export it first if needed.

### Step 4 — Visualize the microphone signal

`meter(token)` asks for a Web Audio microphone stream and connects it to an AnalyserNode. The session token prevents attaching a microphone returned from an obsolete request.

```js
analyser.fftSize = 1024;
ac.createMediaStreamSource(stream).connect(analyser);
analyser.getByteTimeDomainData(data);
analyser.getByteFrequencyData(freq);
```

Canvas draws the time-domain waveform and aggregates FFT bins into 48 displayed frequency bars. RMS of the centered 8-bit waveform yields an approximate digital level:

```
RMS = sqrt(mean((sample - 128)^2))
dBFS ≈ 20 * log10(RMS / 128)
```

This is not calibrated sound pressure (dB SPL) and is not model confidence. The visualization updates with requestAnimationFrame; on stop, release() cancels animation, stops microphone tracks and closes the audio context.

### Step 5 — Record or load audio for research mode

MediaRecorder collects chunks of a short microphone sample. The user can instead choose an audio file. `setBlob()` validates the file size, resets stale model output, and creates a temporary object URL for audio preview. The user can listen to the sample before inference. Object URLs are revoked on replacement or page exit.

`samples(blob)` uses decodeAudioData, checks the clip length, and renders audio through OfflineAudioContext at 16 kHz with one output channel:

```js
const offline = new OfflineAudioContext(
  1, Math.ceil(buffer.duration * 16000), 16000
);
```

Whisper receives the resulting Float32Array. Audio decoding support varies with browser and format.

### Step 6 — Integrate a real pretrained Whisper model

Load Transformers.js lazily, only when the user requests local inference:

```js
const { pipeline, env } = await import(
  'https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1'
);
env.allowLocalModels = false;
const model = await pipeline(
  'automatic-speech-recognition',
  'onnx-community/whisper-tiny',
  { device: 'wasm', dtype: 'q8', progress_callback: onProgress }
);
const result = await model(audioSamples, {
  language: 'arabic', task: 'transcribe',
  chunk_length_s: 30, stride_length_s: 5
});
```

The excerpt uses descriptive variable names; the complete controller is in index.html. The first model load fetches JavaScript, runtime assets and ONNX weights from external providers. Inference is intended to run locally through WebAssembly, not through a remote transcription API. No claim is made that the entire site works offline.

The application measures inference elapsed time after initialization and computes:

```
RTF = inference duration in seconds / audio duration in seconds
```

RTF below 1 means that this particular clip was processed faster than its duration. Initialization, downloads and decoding are excluded. Results depend on the device, browser, clip, runtime and model; there is no claimed benchmark score.

### Step 7 — Normalize Arabic transcripts transparently

In evaluation.js, normalize both reference and hypothesis under identical options. Always apply Unicode NFC and canonical whitespace. Optional Arabic normalization removes a defined set of combining diacritics and tatweel, and maps alef variants to bare alef. Optional punctuation handling replaces Unicode punctuation with spaces.

Do not silently conflate ta marbuta with ha or change all spelling differences. The default illustrative sample intentionally preserves such a distinction. Raw and normalized metrics are displayed side by side; "raw" here means before optional transformations, not before basic NFC and whitespace canonicalization.

### Step 8 — Compute alignment with dynamic programming

Tokenize words by canonical spaces and characters by Unicode code point, excluding whitespace. Given reference sequence A and hypothesis B, construct an edit-distance matrix with first row and column initialized to their indices.

```
D[i,j] = min(
  D[i-1,j] + 1,            deletion
  D[i,j-1] + 1,            insertion
  D[i-1,j-1] + (A[i-1] != B[j-1])
)
```

Trace back from the final matrix cell to produce a sequence of matching, substituted, deleted and inserted units. The tie-break is deterministic (matching diagonal, substitution, deletion, insertion). Multiple optimal paths can exist. The total edit count is independent of the chosen optimal path; individual operation counts can differ.

```
WER = (substitutions + deletions + insertions) / reference word count
CER = analogous distance / reference character count
```

A missing reference is undefined, not zero. Insertions can produce error rates above 100%. The visual CER bar is capped at 100%, while the numeric rate remains uncapped. This implementation uses O(n*m) time and memory to reconstruct the alignment; UI inputs are bounded at 500 UTF-16 code units per field.

### Step 9 — Explain errors visually

evaluation-ui.js calls the same pure function for the raw and processed metrics. Each alignment card contains the reference token, hypothesis token and operation label. The stacked bar shows operation counts as shares of the chosen alignment (not the denominator of WER). Example presets exercise diacritics, substitutions, deletions, insertions and exact matches.

Importing a live or local transcript populates the hypothesis, not the ground truth. If the transcript exceeds the input limit, the interface labels it as truncated. Replace the example reference with the words actually spoken to perform a meaningful evaluation.

### Step 10 — Export, review and reproduce

Session JSON includes recognition mode, selected locale, elapsed time, first observed result time, final transcript and segment arrival timestamps. The evaluation JSON includes input text, normalization flags, raw and processed metrics, counts and detailed alignments. TXT exports only finalized live text. Local audio preview and optional system speech synthesis are for listening; synthesis depends on an installed matching voice.

All exports are initiated by the reviewer and are created locally in the browser. The demo has no application backend, no account, and no server-side storage of transcripts or recordings. Avoid exporting sensitive speech; files remain on your device unless you share them.

## 6. Review checklist

| Check | Expected outcome |
|---|---|
| Open evaluation lab without microphone | Presets and alignment work independently |
| Identical texts | WER and CER = 0% |
| One reference word, three differing hypothesis words | WER may exceed 100% |
| Empty reference | N/A |
| Toggle normalization | Raw metrics unchanged; processed metrics recomputed |
| Deny microphone | Visible error; no fabricated transcript |
| Start, speak, stop | Actual recognition events; finalized text retained until next session |
| Export session JSON | Real session metadata and segment arrival times |
| Record a sample or load a file | Audio preview plays if supported |
| First local model run | Asset progress then inference, or a clear error |
| Evaluate recognized transcript | Hypothesis imported; user must enter accurate reference |
| Narrow viewport / keyboard | Controls remain reachable |

Unit tests cover edit operations, normalization, empty input, Unicode code points, error rates above 100%, accounting and alignment reconstruction. A successful Pages deployment does not prove that the reviewer’s microphone, browser provider, model download or WASM inference works. End-to-end audio testing remains a separate manual check.

## 7. Privacy, security and limitations

- Live SpeechRecognition may send audio to the browser vendor's recognition service. This is disclosed in the UI.
- Local Whisper requires external asset downloads. The portfolio does not intentionally upload local audio to a transcription endpoint.
- No microphone is started automatically. Recording and inference require user interaction.
- No secrets or API keys are embedded. The third-party model/runtime dependencies must remain available.
- Recognition errors, silence, background noise and dialect variation can affect output. Whisper Tiny is a compact multilingual baseline, not a domain-optimized Arabic model.
- Error metrics reflect the chosen reference, tokenization and normalization. A single clip is not evidence of population-level model quality.
- The private source code of Al-Ruqi and other private products is not published here; only public product links and independent demo code are exposed.

## 8. Possible research extensions (not implemented)

A reproducible, licensed Arabic speech corpus with speaker-disjoint splits; dialect-stratified WER/CER; systematic comparison of model sizes and quantization; timestamp-aligned recognition; background-noise tests; a streaming local inference pipeline with overlap handling; and worker-based inference to keep the UI responsive.

## 9. Upstream documentation

- [Web Speech API](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition)
- [Web Audio AnalyserNode](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode)
- [MediaRecorder](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder)
- [Transformers.js](https://huggingface.co/docs/transformers.js/)
- [Whisper Tiny ONNX model card](https://huggingface.co/onnx-community/whisper-tiny)
- [Original Whisper repository](https://github.com/openai/whisper)

## 10. License

The portfolio's original code is subject to the repository [license](../LICENSE). Third-party software, model weights, services and documentation retain their respective licenses and terms.
