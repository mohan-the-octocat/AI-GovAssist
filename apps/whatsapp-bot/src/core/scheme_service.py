import json
import os
from typing import List, Dict, Optional

class SchemeService:
    def __init__(self, data_path: str = "apps/whatsapp-bot/src/data/knowledge_base.json"):
        # Resolving absolute path relative to this file
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # Go up one level from core to src, then to data
        default_path = os.path.join(current_dir, "..", "data", "knowledge_base.json")
        
        self.data_path = default_path if data_path == "apps/whatsapp-bot/src/data/knowledge_base.json" else data_path
            
        self.schemes = self._load_data()

    def _load_data(self) -> List[Dict]:
        try:
            with open(self.data_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Error: Knowledge base not found at {self.data_path}")
            return []

    def get_schemes_by_category(self, category: str) -> List[Dict]:
        """
        Retrieves schemes matching the given category (case-insensitive partial match).
        """
        category = category.lower()
        return [
            s for s in self.schemes 
            if category in s.get("category", "").lower()
        ]

    def get_scheme_summary(self, scheme_id: str) -> str:
        """
        Returns a formatted summary for a scheme.
        """
        scheme = next((s for s in self.schemes if s["id"] == scheme_id), None)
        if not scheme:
            return "Scheme not found."
        
        # Simulating "AI Summarization" to bite-sized bullet points
        summary = (
            f"*{scheme['name']}*\n"
            f"• {scheme['description']}\n"
            f"• *Eligibility*: {scheme['eligibility']}\n"
            f"• *Benefits*: {scheme['benefits']}\n"
            f"• [More Info]({scheme['link']})"
        )
        return summary
