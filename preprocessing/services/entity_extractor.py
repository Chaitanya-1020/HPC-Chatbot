"""
Entity Extractor
"""

import re


class EntityExtractor:

    def __init__(self):

        self.systems = [

            "Frontier",

            "El Capitan",

            "Aurora",

            "Fugaku",

            "LUMI",

            "Leonardo",

            "Summit",

            "Sierra"

        ]

    def extract(self, question: str):

        found = []

        q = question.lower()

        for system in self.systems:

            if system.lower() in q:

                found.append(system)

        return found