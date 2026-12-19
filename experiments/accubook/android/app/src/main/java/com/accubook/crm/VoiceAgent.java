package com.accubook.crm;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Prototype scaffold for Accubook voice-to-text agentic mode.
 * Target: Android 15, 4GB RAM. Hybrid zero-model common path.
 *
 * Flow: STT input -> keyword match -> slot extraction -> missing-slot detection
 *       -> single clarifying question -> action execution.
 *
 * This is a pure-Java skeleton; integrate with Android SpeechRecognizer / TTS
 * and WorkspaceStore in the host Activity. No model dependency for common path.
 * Tiny ONNX/ExecuTorch classifier is a future fallback.
 */
public final class VoiceAgent {
    public static final String INTENT_ADD_CUSTOMER = "add_customer";
    public static final String INTENT_SCHEDULE_JOB = "schedule_job";
    public static final String INTENT_ADD_LINE = "add_line";
    public static final String INTENT_UNKNOWN = "unknown";

    private final Map<String, List<String>> requiredSlots = new HashMap<>();

    public VoiceAgent() {
        requiredSlots.put(INTENT_ADD_CUSTOMER, List.of("contact_name"));
        requiredSlots.put(INTENT_SCHEDULE_JOB, List.of("title", "customer_ref"));
        requiredSlots.put(INTENT_ADD_LINE, List.of("description", "job_ref"));
    }

    /** Process raw STT transcript. Returns action or clarifying question. */
    public VoiceResult process(String transcript) {
        if (transcript == null || transcript.isBlank()) {
            return VoiceResult.clarify("I didn't catch that. Please repeat.");
        }
        String normalized = transcript.toLowerCase().trim();

        String intent = matchIntent(normalized);
        Map<String, String> slots = extractSlots(normalized, intent);

        List<String> missing = missingSlots(intent, slots);
        if (!missing.isEmpty()) {
            return VoiceResult.clarify(buildClarifyingQuestion(intent, missing.get(0)));
        }

        return VoiceResult.execute(intent, slots);
    }

    private String matchIntent(String text) {
        if (text.contains("add customer") || text.contains("new customer") || text.contains("create customer")) {
            return INTENT_ADD_CUSTOMER;
        }
        if (text.contains("schedule") || text.contains("new job") || text.contains("add job")) {
            return INTENT_SCHEDULE_JOB;
        }
        if (text.contains("add line") || text.contains("line item") || text.contains("add material") || text.contains("add labor")) {
            return INTENT_ADD_LINE;
        }
        return INTENT_UNKNOWN;
    }

    private Map<String, String> extractSlots(String text, String intent) {
        Map<String, String> slots = new HashMap<>();
        // Simple pattern extraction; replace with more robust NER later.
        Pattern namePat = Pattern.compile("(?:name|contact|customer)\s+(?:is\s+)?([a-zA-Z ]+)");
        Matcher m = namePat.matcher(text);
        if (m.find()) slots.put("contact_name", m.group(1).trim());

        Pattern titlePat = Pattern.compile("(?:job|title)\s+(?:is\s+)?([a-zA-Z0-9 ]+)");
        m = titlePat.matcher(text);
        if (m.find()) slots.put("title", m.group(1).trim());

        // Date, amount, etc. can be added similarly.
        return slots;
    }

    private List<String> missingSlots(String intent, Map<String, String> slots) {
        List<String> required = requiredSlots.getOrDefault(intent, List.of());
        List<String> missing = new ArrayList<>();
        for (String slot : required) {
            if (!slots.containsKey(slot) || slots.get(slot).isBlank()) {
                missing.add(slot);
            }
        }
        return missing;
    }

    private String buildClarifyingQuestion(String intent, String missingSlot) {
        switch (missingSlot) {
            case "contact_name": return "What is the contact name for the new customer?";
            case "title": return "What is the job title?";
            case "customer_ref": return "Which customer is this job for?";
            case "description": return "What is the description for the line item?";
            case "job_ref": return "Which job should this line item be added to?";
            default: return "Can you provide more details for " + missingSlot + "?";
        }
    }

    public static final class VoiceResult {
        public final boolean isClarification;
        public final String message;
        public final String intent;
        public final Map<String, String> slots;

        private VoiceResult(boolean clarify, String msg, String intent, Map<String, String> slots) {
            this.isClarification = clarify;
            this.message = msg;
            this.intent = intent;
            this.slots = slots == null ? Map.of() : Map.copyOf(slots);
        }

        public static VoiceResult clarify(String message) {
            return new VoiceResult(true, message, null, null);
        }

        public static VoiceResult execute(String intent, Map<String, String> slots) {
            return new VoiceResult(false, "Executing " + intent, intent, slots);
        }
    }
}
