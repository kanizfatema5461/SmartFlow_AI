from langchain_ollama import ChatOllama
from langchain_core.tools import Tool
from tools import calculator, get_date, web_search

# Tools
tools = [
    Tool.from_function(calculator, name="Calculator", description="Use for math calculations"),
    Tool.from_function(get_date, name="DateTime", description="Get current date and time"),
    Tool.from_function(web_search, name="WebSearch", description="Get latest information from internet"),
]

TOOL_DESCRIPTIONS = "\n".join([f"- {t.name}: {t.description}" for t in tools])
TOOL_NAMES = {t.name: t for t in tools}


def create_agent():
    # llm = ChatOllama(model="llama3:latest")
    llm = ChatOllama(model="minimax 2.7:cloud")
    return agent


def agent(input_text: str) -> str:
    llm_model = ChatOllama(model="llama3:latest")

    prompt = f"""You are a helpful AI assistant. You can use tools when needed.

Available tools:
{TOOL_DESCRIPTIONS}

Instructions:
- If you need to use a tool, respond EXACTLY in this format:
  Action: tool_name
  Action Input: argument
- If no tool is needed, just answer the question.

Question: {input_text}

Think step by step."""

    response = llm_model.invoke(prompt).content.strip()

    # Check if model wants to use a tool
    if "Action:" in response and "Action Input:" in response:
        lines = response.split("\n")
        tool_name = None
        tool_arg = None
        for line in lines:
            if line.startswith("Action:"):
                tool_name = line.replace("Action:", "").strip()
            if line.startswith("Action Input:"):
                tool_arg = line.replace("Action Input:", "").strip()

        if tool_name and tool_name in TOOL_NAMES:
            result = TOOL_NAMES[tool_name].invoke(tool_arg)
            # Get final answer with result
            final_prompt = f"""Question: {input_text}
You called {tool_name} with argument {tool_arg}.
Tool result: {result}

Now provide the final answer:"""
            final_response = llm_model.invoke(final_prompt).content.strip()
            return final_response

    return response


# Test
if __name__ == "__main__":
    test = agent("What is 5 + 7?")
    print("5+7 =", test)

    test2 = agent("What's today's date?")
    print("Date:", test2)