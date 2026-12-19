# Accubook Voice-to-Text Agentic Mode

## Overview
Target: Android 15 devices with 4GB RAM. Hybrid zero-model common path with tiny 1-3B 4-bit quantized classifier fallback via ONNX Runtime / ExecuTorch.

## Architecture Layers

### 1. Keyword + Slot-Filling Layer
- Keyword matching on STT transcript for intent detection (e.g., "add customer", "schedule job", "add line item").
- Slot extraction using pattern matching and entity recognition for required fields (name, phone, date, amount, etc.).

### 2. Multiple-Choice Disambiguation with Voice Response
- When ambiguous, present 2-4 options via TTS and accept voice selection (e.g., "Did you mean customer A or B?").

### 3. 20-Questions Binary Splits Seeded by STT Transcript
- For complex disambiguation, binary tree of yes/no questions seeded by initial transcript to converge on intent/slots with minimal turns.

### 4. Context-Ranked Slot Disambiguation
- Rank candidate slot fills by conversation history, recent jobs, customer context, and frequency.

### 5. Tiny Classifier Fallback
- 1-3B parameter model, 4-bit quantized, run via ONNX Runtime or ExecuTorch.
- Used only when keyword path fails or for low-confidence cases.
- Fits in 4GB RAM devices (model ~1-2GB quantized).

### 6. Federated Learning from Contractor Corrections
- On-device logging of user corrections (e.g., "no, I meant...").
- Local fine-tuning or gradient updates; optional aggregation for privacy-preserving model improvement.
- TBI-friendly: low cognitive load, clear confirmations.

### 7. Hybrid Zero-Model Common Path
- 80%+ of interactions handled by deterministic keyword + slots + clarifying questions.
- Model only as fallback to minimize latency, battery, and privacy surface.

## Prototype Scaffold Flow
```
STT input
  -> keyword match (intent)
  -> slot extraction
  -> missing-slot detection
  -> single clarifying question (voice)
  -> action execution (create customer, schedule job, etc.)
```

## Constraints
- No network for core path.
- Offline-first, app-private storage.
- Android SpeechRecognizer / TTS for I/O.
- Reusable hooks from feat/ollama-ci-observatory for on-device inference.

## Related
Issue #121. Check feat/ollama-ci-observatory-20261013 for inference patterns.
