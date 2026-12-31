"""Prototype voice agent pipeline for Accubook.

STT input -> keyword match -> slot extraction -> missing-slot detection
-> single clarifying question -> action execution.

Target: Android 15 / 4 GB RAM. Pure-Python common path with optional
ONNX fallback (see runtime/onnx_runtime.py patterns).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class Slot:
    name: str
    value: Optional[str] = None
    required: bool = True
    candidates: List[str] = field(default_factory=list)


@dataclass
class Intent:
    name: str
    slots: Dict[str, Slot] = field(default_factory=dict)
    confidence: float = 0.0
    source: str = "keyword"


class VoiceAgent:
    """Minimal scaffold. Replace stubs with real STT/TTS/workspace bindings."""

    KEYWORD_RULES = {
        "create_job": ("new job", "create job", "start job", "add job"),
        "mark_paid": ("mark paid", "paid", "payment received"),
        "add_line": ("add line", "add material", "add item"),
        "search_customer": ("find customer", "search customer", "look up"),
        "add_photo": ("add photo", "take picture", "attach photo"),
    }

    def __init__(self) -> None:
        self.context: Dict[str, Any] = {}

    def process_transcript(self, transcript: str) -> Dict[str, Any]:
        """Main entry. Returns action plan or clarifying question."""
        intent = self._match_intent(transcript)
        if not intent:
            return {
                "status": "clarification_needed",
                "question": "I didn't catch that. Did you want to create a job, mark something paid, or search for a customer?",
                "options": ["create job", "mark paid", "search customer"],
            }

        missing = [s for s in intent.slots.values() if s.required and not s.value]
        if missing:
            slot = missing[0]
            return {
                "status": "clarification_needed",
                "question": f"What {slot.name.replace('_', ' ')} should I use?",
                "slot": slot.name,
                "options": slot.candidates[:4],
            }

        return {
            "status": "ready",
            "intent": intent.name,
            "slots": {k: v.value for k, v in intent.slots.items()},
            "action": f"execute_{intent.name}",
        }

    def _match_intent(self, text: str) -> Optional[Intent]:
        low = text.lower()
        for name, keywords in self.KEYWORD_RULES.items():
            if any(k in low for k in keywords):
                intent = Intent(name=name, confidence=1.0, source="keyword")
                # stub slot extraction
                if name == "create_job":
                    intent.slots["customer"] = Slot("customer", required=True)
                    intent.slots["description"] = Slot("description", required=False)
                elif name == "mark_paid":
                    intent.slots["job_id"] = Slot("job_id", required=True)
                    intent.slots["amount"] = Slot("amount", required=False)
                return intent
        return None

    def apply_clarification(self, intent_name: str, slot_name: str, value: str) -> None:
        """User answered the clarifying question."""
        # stub: in real impl update pending intent
        pass


if __name__ == "__main__":
    agent = VoiceAgent()
    print(agent.process_transcript("create a new job for Smith"))
    print(agent.process_transcript("mark the invoice paid"))
