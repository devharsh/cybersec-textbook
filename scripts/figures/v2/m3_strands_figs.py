import os
"""Generative AI Module 3, Chapter 1: Strands Agents, the framework of the course's current labs (Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def strands():
    p = Fig(1180, 610, "Strands Agents: a model, tools, and an agent loop",
            "Six numbered cards. Step 1, a Strands agent has three parts, a model such as Amazon Nova Lite on Amazon "
            "Bedrock, tools, and an agent loop, plus an optional system prompt. Step 2, the tool decorator turns a "
            "Python function into a tool, and its docstring and type hints become the specification the model reads. "
            "Step 3, in the agent loop the model either answers or asks for a tool, Strands runs the tool and returns "
            "the result, and the loop repeats; in the snippet a weather question takes three model calls and two tool "
            "calls. Step 4, structured output passes a Pydantic class as structured_output_model and returns a "
            "validated object. Step 5, the agent object keeps the conversation in agent.messages, trimmed by a sliding "
            "window by default, so a second question can use the first; the model itself is stateless. Step 6, the "
            "course pins strands-agents 1.63.0 and its labs call Nova Lite; pass a model ID, since the default changes "
            "between releases, and the slides' Claude 3.5 Sonnet v2 ID reached end of life on Bedrock in 2026.")
    six(p, [BLUE, BLUE, PURPLE, PURPLE, GREEN, RED], ["robot", "gear", "nodes", "checklist", "memory", "warning"],
        ["Three parts", "Tools", "The agent loop", "Structured output", "Memory", "Versions and models"],
        [["A model (Nova Lite on", "Bedrock), tools, and a loop", "Agent(model=..., tools=[...],",
          "system_prompt=...)", "", "*Model-driven, not chained"],
         ["@tool on a Python function", "Docstring: what it does", "Type hints: its inputs",
          "Both become the spec the", "model reads", "*Functions become tools"],
         ["Model answers or asks for a", "tool; Strands runs it and", "returns the result; repeat",
          "Weather question: 3 model", "calls, 2 tool calls", "*Think, act, observe"],
         ["structured_output_model=", "a Pydantic class", "result.structured_output",
          "is a validated object", "", "*Typed results"],
         ["agent.messages keeps the", "conversation; sliding window", "by default; Null keeps all",
          "The model is stateless;", "the agent object is not", "*History lives on the agent"],
         ["Course pins 1.63.0; labs", "call amazon.nova-lite-v1:0", "Pass a model ID: defaults",
          "change between releases", "Slides' Claude 3.5 v2: EOL", "*Pin and check lifecycle"]])
    p.save(OUT + "bk_strands_agent_loop")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    strands(); print("ok")
