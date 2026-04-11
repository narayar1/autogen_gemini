import asyncio
from doctest import Example
from autogen_agentchat.agents import AssistantAgent
# import google.generativeai as genai
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core.models import ModelInfo
from dotenv import load_dotenv
import os   
import json
import pandas as pd
import re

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
async def generate_customer_data():
 
    assistant = AssistantAgent(
        name= "data_generator",
        model_client=model_client,
        system_message="You are a helpful assistant that generates synthetic data for testing purposes."
    )
    prompt = """
Generate 10 synthetic customer records.

Fields:
- Customer Number
- Customer Name
- Address Line 1
- Phone Number

Return ONLY JSON array like this:

[
 {"Customer Number":"C001","Customer Name":"John Doe","Address Line 1":"123 Main St","Phone Number":"9876543210"}
]
"""

    # Run agent
    response = await assistant.run(task=prompt)

    result_text = response.messages[-1].content

    # Convert JSON → DataFrame
    # data = json.loads(result_text)
    match = re.search(r"\[.*\]", result_text, re.S)

    if not match:
     raise ValueError("No JSON array found in model response")

    json_text = match.group()
    data = json.loads(json_text)
    df = pd.DataFrame(data)

    # Save Excel
    file_name = "synthetic_customer_data.xlsx"
    df.to_excel(file_name, index=False)

    print(f"Excel file created: {file_name}")
    # json_text = re.search(r"\[.*\]", result_text, re.S).group()
    # data = json.loads(json_text)


# Run async function
asyncio.run(generate_customer_data())

  
