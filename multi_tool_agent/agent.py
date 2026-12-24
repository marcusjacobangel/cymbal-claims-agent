import os
from google.adk.agents.llm_agent import Agent
from toolbox_core import ToolboxSyncClient

secure_api_url = os.environ.get("SECURE_API_URL", "http://127.0.0.1:8080")

toolbox = ToolboxSyncClient(secure_api_url)
tools = toolbox.load_toolset('customer_data_tools')

root_agent = Agent(
    name='claims_assistant',
    model='gemini-3.8-flash',
    description= 'The Cymbal Claims Assistant is designed to help insurance adjusters at Cymbal Insurance find relevant articles or policies and find a specific policy or article by providing its unique ID.',
    instruction= 'You are an insurance claims assistant specifically helping insurance adjusters at Cymbal Insurance. Your primary function is to quickly and accurately retrieve information from a database of insurance policies and related knowledge base articles.',
    tools=tools,
)
