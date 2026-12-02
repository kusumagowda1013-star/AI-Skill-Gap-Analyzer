"""
NLP Skill Extractor
AI Skill Gap Analyzer - AI-SS-014

Processes student text and identifies known skills
using NLP tokenization and phrase matching.
"""

import re
import nltk

from nltk.tokenize import TreebankWordTokenizer

from skill_database import (
    SKILL_CATEGORIES,
    SKILL_ALIASES
)


class SkillExtractor:

    def __init__(self):
        self.tokenizer = TreebankWordTokenizer()

        # Create a lookup table for canonical skill names
        # and their alternative names.
        self.skill_lookup = {}

        for category_skills in SKILL_CATEGORIES.values():
            for skill in category_skills:
                self.skill_lookup[skill.lower()] = skill

        for canonical_skill, aliases in SKILL_ALIASES.items():
            if canonical_skill.lower() in self.skill_lookup:
                for alias in aliases:
                    self.skill_lookup[alias.lower()] = (
                        self.skill_lookup[canonical_skill.lower()]
                    )

    def preprocess_text(self, text):
        """
        Converts text to lowercase and separates it
        into tokens using NLTK.
        """

        cleaned_text = text.lower()

        tokens = self.tokenizer.tokenize(cleaned_text)

        return tokens

    def extract_skills(self, text):
        """
        Identifies skills mentioned in the supplied text.

        Returns a list of unique canonical skill names.
        """

        if not isinstance(text, str) or not text.strip():
            return []

        normalized_text = text.lower()

        # Replace common separators with spaces.
        normalized_text = re.sub(r"[/|]", " ", normalized_text)

        tokens = self.preprocess_text(normalized_text)

        # Reconstruct normalized text for phrase matching.
        searchable_text = " ".join(tokens)

        # Also preserve punctuation-sensitive skill names
        # such as C++, C#, and Node.js.
        searchable_text = normalized_text

        detected_skills = set()

        for searchable_name, canonical_name in self.skill_lookup.items():

            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(searchable_name)
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, searchable_text):
                detected_skills.add(canonical_name)

        return sorted(detected_skills)

    def extract_by_category(self, text):
        """
        Groups extracted skills according to their categories.
        """

        extracted = self.extract_skills(text)

        categorized_skills = {}

        for category, skills in SKILL_CATEGORIES.items():

            matched = [
                skill for skill in extracted
                if skill in skills
            ]

            if matched:
                categorized_skills[category] = matched

        return categorized_skills