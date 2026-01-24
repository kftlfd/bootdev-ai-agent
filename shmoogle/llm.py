from typing import List
from shmoogle import types


class LLMResponse:
    def __init__(self, ans: str, funcs: List[types.FunctionCall] | None):
        self.ans = ans
        self.funcs = funcs


def content_to_str(content: types.Content | str) -> str:
    if isinstance(content, str):
        return content

    out = content.role + ":"
    for part in content.parts:
        out += "\n" + part.text
    return out


def run(
    prompt: str | List[types.Content], config: types.GenerateContentConfig | None
) -> LLMResponse:
    funcs: List[types.FunctionCall] = []

    prompt_str = "\n".join(map(content_to_str, prompt))

    if "what files" in prompt_str or "list" in prompt_str:
        funcs.append(types.FunctionCall("get_files_info", {"directory": "."}))
        funcs.append(types.FunctionCall("get_files_info", {"directory": "pkg"}))

    if "read" in prompt_str:
        funcs.append(types.FunctionCall("get_file_content", {"file_path": "main.py"}))

    if "write" in prompt_str:
        funcs.append(
            types.FunctionCall(
                "write_file", {"file_path": "main.txt", "content": "hello"}
            )
        )

    if "run" in prompt_str:
        funcs.append(types.FunctionCall("run_python_file", {"file_path": "main.py"}))

    ans = ""
    if config is not None and config.system_instrucion:
        ans += "I was given insctruction: " + config.system_instrucion
        ans += "\nYet my answer is still:\n"
    ans += "idk, figure it out yourself"

    return LLMResponse(ans, funcs if funcs else None)
