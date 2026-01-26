from typing import List
import shmoogle.types as types
import shmoogle.llm as llm


class UsageMetadata:
    def __init__(self, prompt_tokens: int, candidates_tokens: int):
        self.prompt_token_count = prompt_tokens
        self.candidates_token_count = candidates_tokens


class GenerateContentResponse:
    usage_metadata: UsageMetadata | None
    function_calls: List[types.FunctionCall] | None
    candidates: List[types.Candidate] | None

    def __init__(
        self,
        model: str,
        prompt: str | List[types.Content],
        config: types.GenerateContentConfig | None = None,
    ):
        self.model = model
        self.prompt = prompt
        self.config = config

        res = llm.run(prompt, config)

        self.function_calls = res.funcs
        self.answer = res.ans
        self.candidates = res.candidates
        self.usage_metadata = UsageMetadata(len(prompt), len(res.ans))

    def text(self) -> str:
        return self.answer


class Models:
    def generate_content(
        self,
        model: str,
        contents: str | List[types.Content],
        config: types.GenerateContentConfig | None = None,
    ):
        return GenerateContentResponse(model, contents, config)


class Client:
    def __init__(self, api_key: str | None):
        self.api_key = api_key
        self.models = Models()
