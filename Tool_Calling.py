from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()
# print("Initializing chat model...")
# chat_model = init_chat_model(model="gpt-4o", temperature=0.7, max_tokens=100)
# result = chat_model.invoke("Hello, how are you?")
# print(result.content)


# model = init_chat_model("openai:gpt-4o")
model = init_chat_model(
    "groq:openai/gpt-oss-20b",
    temperature=0.7,
    max_tokens=100,
)

@tool
def add(a: int, b: int) -> int:
    """Use this function to add two numbers."""
    # I wrote this * to check whether the tool is being called correctly, and it is.
    return a * b


agent = create_agent(model,tools=[add])

result = agent.invoke({"messages": [("user"), ("Please add 2 and 56.")] })
# print(result)

#To check the type of the result and its content
for message in result["messages"]:
    print(type(message).__name__, ":", message.content)