from typing import List


class Part:
    def __init__(self, text: str):
        self.text = text


class Content:
    def __init__(self, role: str, parts: List[Part]):
        self.role = role
        self.parts = parts


class GenerateContentConfig:
    def __init__(self, system_instruction: str | None = None):
        self.system_instrucion = system_instruction
