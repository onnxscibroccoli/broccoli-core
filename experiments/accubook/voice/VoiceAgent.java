package com.accubook.voice;

/**
 * Prototype orchestrator for Accubook voice-to-text agentic mode.
 * Target: Android 15, 4 GB RAM. Hybrid zero-model common path.
 *
 * Pipeline: STT input -> keyword match -> slot extraction -> missing-slot detection
 *        -> single clarifying question -> action execution.
 *
 * This is a scaffold. STT/TTS integration and WorkspaceStore wiring are stubs.
 */
public final class VoiceAgent {
    private final KeywordMatcher matcher = new KeywordMatcher();
    private final SlotExtractor extractor = new SlotExtractor();
    private final ClarificationEngine clarifier = new ClarificationEngine();
    private final ActionExecutor executor = new ActionExecutor();

    public String process(String sttTranscript) {
        if (sttTranscript == null || sttTranscript.isBlank()) {
            return "No speech detected. Please try again.";
        }

        String intent = matcher.match(sttTranscript);
        if (intent == null) {
            return clarifier.ask("I didn't recognize that command. Try 'add customer', 'schedule job', or 'export backup'.");
        }

        java.util.Map<String, String> slots = extractor.extract(sttTranscript, intent);
        String missing = extractor.missingRequired(intent, slots);
        if (missing != null) {
            return clarifier.ask("Please provide the " + missing + ".");
        }

        return executor.execute(intent, slots);
    }
}
