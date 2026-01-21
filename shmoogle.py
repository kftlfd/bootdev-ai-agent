class GenerateContentResponse:
    def __init__(self, model: str, prompt: str, answer: str):
        self.model = model
        self.prompt = prompt
        self.answer = answer

    def text(self) -> str:
        return "\n".join(
            [
                f'You asked "{self.model}": {self.prompt}',
                f"Answer: {self.answer}",
            ]
        )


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
