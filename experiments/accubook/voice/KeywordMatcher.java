package com.accubook.voice;

import java.util.Locale;
import java.util.Map;

/** Lexicon-based keyword matcher. Zero-model common path. */
public final class KeywordMatcher {
    private static final Map<String, String> LEXICON = Map.of(
        "customer", "add_customer",
        "job", "schedule_job",
        "line", "add_line",
        "item", "add_line",
        "export", "export_invoice",
        "invoice", "export_invoice",
        "backup", "export_backup",
        "zip", "export_backup"
    );

    public String match(String transcript) {
        String lower = transcript.toLowerCase(Locale.US);
        for (Map.Entry<String, String> entry : LEXICON.entrySet()) {
            if (lower.contains(entry.getKey())) {
                return entry.getValue();
            }
        }
        return null;
    }
}
