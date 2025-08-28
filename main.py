from typing import Annotated

from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage
from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages


class State(TypedDict):
    messages: Annotated[list, add_messages]


graph_builder = StateGraph(State)


llm = init_chat_model("llama3", model_provider="ollama")


def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}


# The first argument is the unique node name
# The second argument is the function or object that will be called whenever
# the node is used.
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)
graph = graph_builder.compile()
# Store conversation history
messages = []
while True:
    try:
        user_input = input("User: ")
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break
        messages.append(HumanMessage(content=user_input))
        response = graph.invoke({"messages": messages})
        ai_message = response["messages"][-1]
        messages.append(ai_message)
        print("Assistant:", ai_message.content)
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
        break
    except Exception:
        # fallback if input() is not available
        user_input = "What do you know about LangGraph?"
        print("User: " + user_input)
        response = graph.invoke({"messages": [HumanMessage(content=user_input)]})
        print("Assistant:", response["messages"][-1].content)
        break