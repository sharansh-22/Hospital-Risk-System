import re
from typing import Dict, Optional

class DiseaseStandardizer:
    """
    Standardizes raw disease names and diagnostic codes into a canonical set
    of research-friendly target categories (e.g., 'Influenza', 'Pneumonia', 'Asthma').
    """

    def __init__(self, synonym_map: Optional[Dict[str, str]] = None):
        # Default mapping logic for standardization
        self.synonym_map = synonym_map or {
            r'(?i).*influenza.*|.*flu.*': 'Influenza',
            r'(?i).*pneumonia.*': 'Pneumonia',
            r'(?i).*covid.*|.*sars-cov-2.*': 'COVID-19',
            r'(?i).*asthma.*': 'Asthma',
            r'(?i).*cardiovascular.*|.*heart failure.*|.*myocardial.*': 'Cardiovascular Disease',
            r'(?i).*bronchitis.*': 'Bronchitis',
            r'(?i).*gastroenteritis.*|.*stomach flu.*': 'Gastroenteritis'
        }

    def standardize_name(self, raw_name: str) -> str:
        """
        Maps a raw, messy diagnosis name to its canonical name using regex patterns.
        If no pattern matches, returns the string capitalized.
        """
        if not isinstance(raw_name, str) or not raw_name.strip():
            return "Unknown"

        clean_name = raw_name.strip()
        for pattern, canonical in self.synonym_map.items():
            if re.match(pattern, clean_name):
                return canonical
        
        return clean_name.title()

    def standardize_code(self, raw_code: str) -> str:
        """
        Cleans diagnosis/ICD codes by stripping whitespace and punctuation.
        """
        if not isinstance(raw_code, str):
            return "UNKNOWN"
        return re.sub(r'[^A-Z0-9]', '', raw_code.strip().upper())
