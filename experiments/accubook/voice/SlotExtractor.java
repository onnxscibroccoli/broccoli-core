package com.accubook.voice;

import java.util.HashMap;
import java.util.Map;
import java.util.Set;

/** Pattern-based slot extractor. Minimal for prototype. */
public final class SlotExtractor {
    private static final Map<String, Set<String>> REQUIRED = Map.of(
        "add_customer", Set.of("contact_name"),
        "schedule_job", Set.of("title", "customer"),
        "add_line", Set.of("description"),
        "export_invoice", Set.of(),
        "export_backup", Set.of()
    );

    public Map<String, String> extract(String transcript, String intent) {
        Map<String, String> slots = new HashMap<>();
        // Stub: real implementation would use regex / simple NLP patterns
        // seeded by the STT transcript.
        if (transcript.toLowerCase().contains("today")) {
            slots.put("date", "today");
        }
        return slots;
    }

    public String missingRequired(String intent, Map<String, String> slots) {
        Set<String> required = REQUIRED.getOrDefault(intent, Set.of());
        for (String slot : required) {
            if (!slots.containsKey(slot)) {
                return slot.replace('_', ' ');
            }
        }
        return null;
    }
}
