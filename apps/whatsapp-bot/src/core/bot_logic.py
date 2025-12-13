from typing import Dict, Any
from .scheme_service import SchemeService

class BotLogic:
    def __init__(self):
        self.scheme_service = SchemeService()
        self.categories_map = {
            "1": "Financial",
            "2": "Insurance",
            "3": "Mobility"
        }

    def process_message(self, message: str, user_id: str) -> str:
        """
        Process incoming user message and return a text response.
        In a real app, this would handle state/context per user.
        """
        msg_lower = message.strip().lower()

        # Simple keyword matching for navigation
        if msg_lower in ["hi", "hello", "menu", "start"]:
            return (
                "Welcome to Arogya Sahayak! How can I help you today?\n\n"
                "1. *Financial Security* (Old Age Pensions)\n"
                "2. *Health & Life Insurance*\n"
                "3. *Mobility & Home Healthcare*\n\n"
                "Reply with the number to explore."
            )

        if msg_lower == "1":
            return self._list_schemes("Financial")
        elif msg_lower == "2":
            return self._list_schemes("Insurance")
        elif msg_lower == "3":
            return self._list_schemes("Mobility")

        # Check if looking for details (blind check for simplicity without proper state)
        # In a real bot, we'd cache the last shown list.
        # Here we just search if the user typed a scheme ID or Name, but for MVP let's guide them.
        
        return "I didn't understand that. Please reply with 'Menu' to see options."

    def _list_schemes(self, category: str) -> str:
        schemes = self.scheme_service.get_schemes_by_category(category)
        if not schemes:
            return f"No schemes found for {category}."
        
        response = [f"Here are the {category} schemes:\n"]
        for scheme in schemes:
            # According to story: "concise overview... bullet points"
            # We can either list them and ask to select, or show all if few.
            # Story says "concise overview of the relevant schemes."
            summary = self.scheme_service.get_scheme_summary(scheme["id"])
            response.append(summary + "\n")
        
        return "\n".join(response)
