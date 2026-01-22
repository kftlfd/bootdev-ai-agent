from typing import List


class Part:
    def __init__(self, text: str):
        self.text = text


class Content:
    def __init__(self, role: str, parts: List[Part]):
        self.role = role
        self.parts = parts
