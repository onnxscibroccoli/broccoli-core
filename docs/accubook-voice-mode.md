# Accubook Voice-to-Text Agentic Mode

**Issue:** https://github.com/onnxscibroccoli/broccoli-core/issues/121
**Target:** Android 15, 4GB RAM devices (e.g. Galaxy A14 5G class)
**Status:** Design + prototype scaffold (v1)

## Overview

Hybrid zero-model common path with optional tiny on-device classifier fallback. All processing local-first. No mandatory cloud, no telemetry of customer data.

## Architecture Layers

### 1. Keyword + Slot-Filling Layer
- Keyword match on STT transcript against known intents/actions (create_job, mark_paid, add_line, search_customer, etc.).
- Slot extraction via simple patterns and entity dictionaries (customer name, amount, date, job type).
- Built on existing `runtime/onnx_runtime.py` keyword fallback as baseline.

### 2. Multiple-Choice Disambiguation with Voice Response
- When intent or slot is ambiguous, present 2-4 options via TTS or on-screen list.
- User responds by voice (yes/no/number/option text) or tap.
- Single clarifying question per turn to keep latency low.

### 3. 20-Questions Binary Splits Seeded by STT Transcript
- For complex missing context (e.g. job category, customer disambiguation), use binary decision tree.
- Seeded by initial STT transcript and current workspace context (open jobs, recent customers).
- Not hard-capped at 20; early exit when confidence is high.

### 4. Context-Ranked Slot Disambiguation
- Rank candidate slot values by recency, frequency, and spatial/temporal context (current job, location if available).
- Prefer highest-ranked match; ask only if top two are close.

### 5. Tiny 1-3B 4-bit Quantized Classifier Fallback
- Via ONNX Runtime or ExecuTorch.
- Used only when keyword path fails or confidence is low.
- Target model size < 1.5 GB RAM footprint at runtime (4-bit quant).
- Loads lazily; falls back silently to keyword path if model missing or OOM.

### 6. Federated Learning from Contractor Corrections
- Local corrections (user overrides intent/slot) stored encrypted in workspace.
- Optional opt-in aggregation (no raw transcripts leave device).
- Future: differential privacy or secure aggregation hooks. Not implemented in v1.

### 7. Hybrid Zero-Model Common Path
- 80%+ of commands handled by pure keyword + rule + context ranking with zero model load.
- Model only for rare/complex utterances.
- Explicit memory-pressure gate: refuse model load if MemAvailable < 400 MiB.

## Prototype Scaffold

Pipeline:

```
STT input
  -> keyword match (intent)
  -> slot extraction
  -> missing-slot detection
  -> single clarifying question (if needed)
  -> action execution (workspace CSV/JSON mutation)
```

See `accubook/voice/agent.py` for the scaffold.

## On-Device Inference Hooks

Reusable patterns from `feat/ollama-ci-observatory-20261013` (observatory workflow) and existing `runtime/onnx_runtime.py`.
- Lazy session load.
- Health check before inference.
- Pure-Python fallback always present.

## Memory & Platform Constraints

- Android 15 / 4 GB RAM class.
- Prefer Termux/Python path first; Android native bindings later.
- No persistent large model resident; unload after idle timeout.

## Next Steps

- Integrate real STT (Android SpeechRecognizer or on-device Whisper-tiny).
- Add TTS for clarifying questions.
- Bind actions to Accubook workspace schema (customers, jobs, lines).
- Device acceptance tests under memory pressure.

See also `docs/accubook-errors-draft-testing.md` for constraints from prior draft testing.
