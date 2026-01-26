from typing import List
from shmoogle import types


class LLMResponse:
    def __init__(
        self,
        ans: str,
        funcs: List[types.FunctionCall] | None = None,
        candidates: List[types.Candidate] | None = None,
    ):
        self.ans = ans
        self.funcs = funcs
        self.candidates = candidates


def content_to_str(content: types.Content | str) -> str:
    if isinstance(content, str):
        return content

    out = content.role + ":"
    for part in content.parts:
        out += "\n" + part.text
    return out


def has_prev_response(content: str | List[types.Content]) -> bool:
    if isinstance(content, str):
        return False

    return any(c.role == "agent" for c in content)


def run(
    prompt: str | List[types.Content], config: types.GenerateContentConfig | None
) -> LLMResponse:
    ans = ""
    if config is not None and config.system_instrucion:
        ans += "I was given insctruction: " + config.system_instrucion
        ans += "\nYet my answer is still:\n"
    ans += "idk, figure it out yourself"

    if has_prev_response(prompt):
        return LLMResponse(ans)

    funcs: List[types.FunctionCall] = []

    def call_func(func_name: str, args: dict):
        funcs.append(types.FunctionCall(func_name, args))

    def list_files(dir: str):
        call_func("get_files_info", {"directory": dir})

    def read_file(file: str):
        call_func("get_file_content", {"file_path": file})

    def write_file(file: str, content: str):
        call_func("write_file", {"file_path": file, "content": content})

    def run_script(file: str, args: List[str] | None = None):
        call_func("run_python_file", {"file_path": file, "args": args})

    prompt_str = "\n".join(map(content_to_str, prompt))

    def p(*search_terms: str):
        return any(term in prompt_str for term in search_terms)

    if p("what files"):
        for term, dir in [
            ("root", "."),
            ("pkg", "pkg"),
        ]:
            if p(term):
                list_files(dir)

    if p("read", "get", "content"):
        for term in [
            "main.py",
            "lorem.txt",
        ]:
            if p(term):
                read_file(term)

    if p("write", "create"):
        for file, content in [
            ("main.txt", "hello"),
            ("README.md", "# calculator"),
        ]:
            if p(file):
                write_file(file, content)

    if p("run"):
        for terms, file, args in [
            (["main"], "main.py", None),
            (["tests"], "tests.py", None),
        ]:
            if p(*terms):
                run_script(file, args)

    if p("how does the calculator render"):
        list_files(".")
        read_file("pkg/render.py")

    if funcs:
        return LLMResponse(
            "",
            funcs,
            [types.Candidate(types.Content(role="agent", parts=[types.Part("")]))],
        )

    return LLMResponse(ans)
