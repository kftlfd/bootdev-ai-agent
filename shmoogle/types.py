from enum import Enum
from typing import List


class Part:
    def __init__(self, text: str):
        self.text = text


class Content:
    def __init__(self, role: str, parts: List[Part]):
        self.role = role
        self.parts = parts


Type = Enum("Type", ["STRING", "OBJECT", "LIST"])


class Schema:
    def __init__(
        self, type: Type, description: str | None = None, properties: dict | None = None
    ):
        self.type = type
        self.description = description
        self.props = properties


class FunctionDeclaration:
    def __init__(self, name: str, description: str, parameters: Schema):
        self.name = name
        self.description = description
        self.params = parameters


class FunctionCall:
    def __init__(self, name: str | None, args: dict | None):
        self.name = name
        self.args = args


class Tool:
    def __init__(self, function_declarations: List[FunctionDeclaration] | None = None):
        self.funcs = function_declarations


class GenerateContentConfig:
    def __init__(
        self, system_instruction: str | None = None, tools: List[Tool] | None = None
    ):
        self.system_instrucion = system_instruction
        self.tools = tools
