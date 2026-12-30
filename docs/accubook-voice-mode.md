# Accubook Voice-to-Text Agentic Mode

**Status:** Design + prototype scaffold (v1). Target: Android 15, 4 GB RAM devices.
**Related issue:** #121

## Overview

Hybrid agentic framework that prioritizes a zero-model common path for latency and memory constraints, falling back to a tiny on-device quantized classifier only when necessary. Designed for field-service contractors on low-RAM Android devices.

## Architecture Layers

### 1. Keyword + Slot-Filling Layer
- Keyword matching against a small, domain-specific intent lexicon (customers, jobs, line items, export, backup).
- Slot extraction via lightweight regex / pattern matchers seeded by the STT transcript.
- No neural model required for the common path.

### 2. Multiple-Choice Disambiguation with Voice Response
- When multiple entities match (e.g., several customers named "Smith"), present a short spoken multiple-choice prompt.
- Accept spoken selection ("first", "second", "the one in Boston") or numeric confirmation.
- Limit choices to 3-4 options to stay within short-term memory and TTS constraints.

### 3. 20-Questions Binary Splits Seeded by STT Transcript
- For large candidate sets, perform binary (or low-arity) splits guided by the original transcript and context (date, location, recent activity).
- Example: "Is the job for today or later?" -> further refinement.
- Terminates after a hard limit of questions or when a unique match is reached.

### 4. Context-Ranked Slot Disambiguation
- Rank candidate slot values by recency, frequency, and geographic/temporal proximity to the current session.
- Prefer the highest-ranked unambiguous value; ask only when confidence is low.

### 5. Tiny 1-3B 4-bit Quantized Classifier Fallback
- Used only when the zero-model path cannot resolve the intent or a required slot.
- Target model size: 1-3B parameters, 4-bit quantization, run via ONNX Runtime or ExecuTorch.
- Memory budget: stay under ~1.5 GB peak to leave headroom on a 4 GB device.
- Check `feat/ollama-ci-observatory` branch for reusable on-device inference hooks (observatory patterns, not full Ollama runtime).

### 6. Federated Learning from Contractor Corrections
- Log anonymized correction events (user override of a predicted slot or intent).
- Aggregate locally; optional opt-in upload of differential updates for future model improvement.
- No raw transcripts or customer PII leave the device by default.

### 7. Hybrid Zero-Model Common Path
- Fast path: keyword match + slot extraction + single clarifying question if needed -> action.
- Slow path: only if fast path confidence is below threshold, invoke the quantized classifier.
- Goal: majority of field utterances complete without loading a model.

## Prototype Scaffold

Pipeline:
```
STT input -> keyword match -> slot extraction -> missing-slot detection
         -> single clarifying question (voice) -> action execution
```

Location: `experiments/accubook/voice/`
- `VoiceAgent.java` — orchestrator
- `KeywordMatcher.java` — lexicon-based intent detection
- `SlotExtractor.java` — pattern-based slot filling
- `ClarificationEngine.java` — generates one clarifying question
- `ActionExecutor.java` — maps resolved intent+slots to WorkspaceStore operations

## Constraints
- Android 15, 4 GB RAM target.
- No INTERNET permission required for the common path.
- Compatible with existing offline Accubook MVP (`experiments/accubook/android`).
- Do not introduce privileged APIs or background services.

## Next Steps
- Integrate Android SpeechRecognizer for STT and TTS for clarification responses.
- Wire ActionExecutor to WorkspaceStore methods.
- Add unit tests for keyword/slot paths.
- Evaluate ONNX Runtime Mobile / ExecuTorch binary size and peak RSS on a 4 GB device.
- Document measured memory and latency on target hardware.
