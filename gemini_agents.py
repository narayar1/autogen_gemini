import asyncio
from autogen_agentchat.agents import AssistantAgent
import google.generativeai as genai
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core.models import ModelInfo
from dotenv import load_dotenv
import os   

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
model_name = os.environ.get("GEMINI_MODEL")

model_client   = OpenAIChatCompletionClient(    
    model=model_name,
    api_key=GOOGLE_API_KEY,
    api_type = "google",
    model_info=ModelInfo(
        vision=True,
        function_calling=True,
        temperature=0.7,
        json_output=True,
        structured_output=True,
        family="unknown",

    )
)
assistant = AssistantAgent(
    name="GeminiAssistant",
    model_client=model_client,
    system_message="You are a helpful assistant."
)
async def main():
    # user_message = "Tell me a joke about programming."
    result = await assistant.run(task="Tell me a joke about programming.")
    print("Assistant:", result.messages[-1].content)

asyncio.run(main())



