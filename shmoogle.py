class UsageMetadata:
    def __init__(self, prompt_tokens: int, candidates_tokens: int):
        self.prompt_token_count = prompt_tokens
        self.candidates_token_count = candidates_tokens


class GenerateContentResponse:
    usage_metadata: UsageMetadata | None

    def __init__(self, model: str, prompt: str, answer: str):
        self.model = model
        self.prompt = prompt
        self.answer = answer
        self.usage_metadata = UsageMetadata(len(prompt), len(answer))

    def text(self) -> str:
        return self.answer


class Models:
    def generate_content(self, model: str, contents: str):
        ans = "idk, figure it out yourself"
        return GenerateContentResponse(model, contents, ans)


class Client:
    def __init__(self, api_key: str | None):
        self.api_key = api_key
        self.models = Models()


class genai:
    Client = Client
