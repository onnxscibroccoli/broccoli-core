package com.accubook.voice;

/** Generates a single clarifying question for voice response. */
public final class ClarificationEngine {
    public String ask(String question) {
        // In a full implementation this would trigger TTS.
        return "Clarification needed: " + question;
    }
}
