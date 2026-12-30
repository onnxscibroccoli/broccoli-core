# Accubook Voice Mode Prototype

Scaffold for the voice-to-text agentic framework described in `docs/accubook-voice-mode.md`.

## Files
- `VoiceAgent.java` — pipeline orchestrator
- `KeywordMatcher.java` — zero-model intent detection
- `SlotExtractor.java` — required-slot detection
- `ClarificationEngine.java` — single clarifying question
- `ActionExecutor.java` — action stub

## Build / Integration
These classes are not yet wired into the Android project. To include them:
1. Move or copy into `experiments/accubook/android/app/src/main/java/com/accubook/voice/`.
2. Add a voice-entry button in `MainActivity` that calls `new VoiceAgent().process(transcript)`.
3. Integrate Android `SpeechRecognizer` and `TextToSpeech`.

## Target
Android 15, 4 GB RAM. Common path must not load a neural model.
