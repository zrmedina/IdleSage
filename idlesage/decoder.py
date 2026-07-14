"""
decoder.py

Utility functions for decoding common IdleOn save structures.

This file should stay generic.
Specific game systems (Cards, Equipment, Talents, etc.)
will eventually get their own decoder modules.
"""


class Decoder:
    @staticmethod
    def remove_blank_entries(values):
        """
        Removes placeholder values from a list.

        Example:
            ["eye", "frog", "B", "B"]

        becomes

            ["eye", "frog"]
        """

        cleaned = []

        for value in values:

            if value in ("B", "", None):
                continue

            cleaned.append(value)

        return cleaned

    @staticmethod
    def cards(values):
        """
        Returns only equipped cards.
        """

        return Decoder.remove_blank_entries(values)