# Accubook Voice Prototype

Pure-Python scaffold for the voice-to-text agentic path.

## Run

```bash
python3 -m accubook.voice.agent
```

## Integration points

- STT: Android SpeechRecognizer or on-device model (future).
- Workspace: read/write Accubook CSV/JSON under workspace directory.
- Fallback classifier: reuse patterns from `runtime/onnx_runtime.py`.
- Memory gate: check MemAvailable before any model load.

See `docs/accubook-voice-mode.md` for full design.
