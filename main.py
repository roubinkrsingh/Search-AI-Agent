from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import Tool
from langchain.agents import initialize_agent, AgentType

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

def multiply_numbers(input_text: str):
    nums = input_text.split()

    if len(nums) != 2:
        return "Give two numbers"

    a = int(nums[0])
    b = int(nums[1])

    return str(a * b)


tool = Tool(
    name="MultiplyTool",
    func=multiply_numbers,
    description="Multiply two numbers. Input format: '10 20'"
)

agent = initialize_agent(
    tools=[tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)


def main():
    print("Hello from search-ai-agent!")
    response = agent.invoke( "Use the tool and multiply 15 and 8")

    print("\nFinal Answer:")
    print(response)


if __name__ == "__main__":
    main()
