from typing import List, TypedDict, Literal
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.pydantic_v1 import BaseModel, Field
from langgraph.graph import END, StateGraph, START

# --- 2026 Specification Compliance ---
# Using StateGraph with automatic retry logic and strictly typed state.

# --- State Definition ---
class GraphState(TypedDict):
    """
    Represents the state of our graph.
    """
    question: str
    generation: str
    documents: List[str]
    iteration_count: int

# --- Nodes ---
def retrieve(state: GraphState):
    print("---RETRIEVE---")
    question = state["question"]
    # Mock retrieval
    documents = [f"Document related to {question}"]
    return {"documents": documents, "question": question}

def generate(state: GraphState):
    print("---GENERATE---")
    question = state["question"]
    documents = state["documents"]
    # Mock generation
    generation = f"Answer to '{question}' based on {documents}"
    return {"generation": generation}

def grade_documents(state: GraphState):
    print("---CHECK RELEVANCE---")
    documents = state["documents"]
    # Mock grading logic
    if "related" in documents[0]:
        return "useful"
    return "not useful"

def rewrite(state: GraphState):
    print("---REWRITE QUESTION---")
    question = state["question"]
    better_question = f"Improved question about: {question}"
    return {"question": better_question}

# --- Conditional Edges ---
def decide_to_generate(state: GraphState):
    print("---DECIDE TO GENERATE---")
    # In a real app, this would use the grade
    if "useful" in grade_documents(state):
        return "generate"
    else:
        return "rewrite"

# --- Build Graph ---
workflow = StateGraph(GraphState)

# Define the nodes
workflow.add_node("retrieve", retrieve)
workflow.add_node("generate", generate)
workflow.add_node("rewrite", rewrite)

# Build graph
workflow.add_edge(START, "retrieve")
workflow.add_conditional_edges(
    "retrieve",
    decide_to_generate,
    {
        "generate": "generate",
        "rewrite": "rewrite",
    },
)
workflow.add_edge("rewrite", "retrieve")
workflow.add_edge("generate", END)

# Compile
app = workflow.compile()

if __name__ == "__main__":
    inputs = {"question": "LangGraph RAG", "iteration_count": 0}
    for output in app.stream(inputs):
        for key, value in output.items():
            print(f"Node '{key}':")
    print("\nFinal Generation:", value.get("generation"))
