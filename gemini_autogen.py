import google.generativeai as genai
from autogen_core.models import ChatCompletionClient
from autogen_core.models import LLMMessage, ModelResponse


class GeminiChatCompletionClient(ChatCompletionClient):
    def __init__(self, model="gemini-2.5-flash-lite", api_key=None):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model)

    async def create(self, messages: list[LLMMessage], **kwargs) -> ModelResponse:
        # Convert AutoGen messages → Gemini prompt
        prompt = "\n".join([m.content for m in messages])

        response = self.model.generate_content(prompt)

        return ModelResponse(
            content=response.text,
            model=self.model.model_name
        )
