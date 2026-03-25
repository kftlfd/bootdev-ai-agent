# agent

A [boot.dev]() AI-chatbot/agent project

## Usage

1. Use Python >=3.12 (e.g. with `uv`)

   ```sh
   uv venv
   uv sync
   ```

2. Prepare `.env`

   ```sh
   cp .env.example .env
   # edit .env
   ```

3. Run

   ```sh
   uv run main.py "your prompt here"
   ```

   or

   ```sh
   source .venv/bin/activate
   python main.py "your prompt here"
   ```

## AI providers

By default, a mock of `google-genai` package is used. To use the actual `google-genai` and Google models, rename or delete the `google/` directory, and be sure to add the actual API key to `.env`.
