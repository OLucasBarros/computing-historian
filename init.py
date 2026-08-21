# Before running the sample:
#    pip install azure-ai-projects>=2.1.0
#    pip install python-dotenv
#    pip install openai

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

endpoint = os.getenv("endpoint")
if not endpoint:
    raise ValueError("The endpoint variable is missing from the .env file.")

api_key = os.getenv("api_key")
if not api_key:
    raise ValueError("The api_key variable is missing from the .env file.")

my_agent = "computing-historian"
my_version = "1"

openai_client = OpenAI(
    api_key=api_key,
    base_url=f"{endpoint}/openai/v1",
)

# Reference the agent to get a response
response = openai_client.responses.create(
    input=[{"role": "user", "content": "Tell me what you can help with."}],
    extra_body={"agent_reference": {"name": my_agent, "version": my_version, "type": "agent_reference"}},
)

print(f"Response output: {response.output_text}")
input("\nPress Enter to exit...")