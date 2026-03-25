from enum import Enum
from typing import List


class FunctionResponse:
    def __init__(self, response: dict | None = None):
        self.response = response


class Part:
    def __init__(self, text: str, function_response: FunctionResponse | None = None):
        self.text = text
        self.function_response = function_response

    @classmethod
    def from_function_response(cls, name: str, response: dict):
        text = f'Function call "{name}" response:'
        for key, val in response.items():
            text += f"\n{key}: {str(val)}"
        return Part(text, FunctionResponse(response))


class Content:
    def __init__(self, role: str, parts: List[Part]):
        self.role = role
        self.parts = parts


class Candidate:
    def __init__(self, content: Content | None = None):
        self.content = content


Type = Enum("Type", ["STRING", "OBJECT", "ARRAY"])


class Schema:
    def __init__(
        self,
        type: Type,
        description: str | None = None,
        properties: dict | None = None,
        items: "Schema | None" = None,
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
