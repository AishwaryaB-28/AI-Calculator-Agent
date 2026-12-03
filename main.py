from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(a: float, b: float) ->str:
    """Useful for performing basic arithmetic calculations with numbers"""
    print("Tool has been called.")
    return f"The sum of {a} and {b} is {a+b}"

def main():
    model = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

    tools = [calculator]
    agent_executor = create_agent(model, tools)

    print("Welcome! I'm your AI assistant.Type 'quit' to exit.")
    print("You can ask me to perform calculation or chat with me.")

    while True:
        user_input = input("\nyou: ").strip()

        if user_input == "quit":
            break
        print("\nAssistant: ",end = "")

        for chunk in agent_executor.stream(
            {"messages":[HumanMessage(content=user_input)]}
        ):
            if "model" in chunk and "messages" in chunk["model"]:
                for message in chunk ["model"]["messages"]:
                    print(message.content, end=" ")
                print()
                
if __name__ == "__main__":
 main()    

 