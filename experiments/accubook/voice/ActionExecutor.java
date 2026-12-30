package com.accubook.voice;

import java.util.Map;

/** Maps resolved intent + slots to Accubook WorkspaceStore actions. Stub. */
public final class ActionExecutor {
    public String execute(String intent, Map<String, String> slots) {
        return switch (intent) {
            case "add_customer" -> "Would add customer (stub). Slots: " + slots;
            case "schedule_job" -> "Would schedule job (stub). Slots: " + slots;
            case "add_line" -> "Would add line item (stub). Slots: " + slots;
            case "export_invoice" -> "Would export invoice (stub).";
            case "export_backup" -> "Would export backup ZIP (stub).";
            default -> "Unknown intent: " + intent;
        };
    }
}
