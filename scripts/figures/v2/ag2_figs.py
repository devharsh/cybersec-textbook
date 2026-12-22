import os
"""Agentic AI Applications, Module 2: reasoning and planning, building agents (sessions, memory, flows, MCP,
frameworks), responsible agents, and evaluating agents (Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def reasoning():
    p = Fig(1180, 610, "Reasoning and planning: from fast answers to deliberate plans",
            "Six numbered cards. Step 1, LLMs predict the next token, so they can fail at simple rule-following, such "
            "as adding numbers written in symbols or decoding a rare cipher shift. Step 2, chain-of-thought prompting "
            "asks for intermediate steps, with worked examples or with the zero-shot cue, think step by step. Step 3, "
            "plan-and-execute writes the whole plan first and replans only if the plan fails, which uses fewer model "
            "calls when the plan holds. Step 4, ReAct thinks, acts, and observes one step at a time, so it adapts "
            "mid-task at the cost of a model call per step. Step 5, reflection has the model or a second model "
            "critique a result and try again; Reflexion keeps the critiques in memory and LATS adds tree search. "
            "Step 6, reasoning models are trained, often with reinforcement learning, to think before answering; they "
            "are slower and cost more, and size varies, Phi-4-reasoning has 14 billion parameters.")
    six(p, [RED, BLUE, BLUE, PURPLE, PURPLE, GREEN], ["warning", "checklist", "document", "gear", "search", "chip"],
        ["Where LLMs slip", "Chain-of-thought", "Plan-and-execute", "ReAct", "Reflection", "Reasoning models"],
        [["Next-token prediction", "Symbols for digits: <= 7.5%", "accuracy in one 2025 study",
          "Rare cipher shifts fail", "more than common ones", "*Patterns, not rules"],
         ["Ask for the steps first", "Few-shot: worked examples", "Zero-shot: think step by",
          "step (Kojima et al. 2022)", "", "*Show the work"],
         ["Plan everything first", "Then run the plan", "Replan only on failure",
          "Fewer model calls if the", "plan holds", "*Plan once, act"],
         ["Think, act, observe", "One step at a time", "Adapts after each result",
          "One model call per step", "", "*Adapt as you go"],
         ["Critique, then retry", "Reflexion: keep critiques", "in memory (Shinn 2023)",
          "LATS: reflection plus", "tree search (Zhou 2024)", "*Learn from the last try"],
         ["Trained to think first", "Often with RL rewards", "Slower and costlier",
          "Not always huge: Phi-4-", "reasoning is 14B", "*Use for hard problems"]])
    p.save(OUT + "bk_ag2_reasoning")


def building():
    p = Fig(1180, 610, "Building an agent: session, memory, flow, tools, and framework",
            "Six numbered cards. Step 1, a session starts at the first interaction and holds the conversation, the "
            "agent's state, and its tools. Step 2, short-term memory is the recent conversation inside the context "
            "window, trimmed by a sliding window, and long-term memory is an external store that lasts across "
            "sessions. Step 3, long-term memory comes in three kinds: episodic for what happened, semantic for facts, "
            "and procedural for rules, updated in the hot path or in the background. Step 4, the agent flow sets how "
            "many loops are allowed, which tools need credentials, and where a person must approve, such as before "
            "deleting data. Step 5, MCP connects tools; its message types are requests, results, errors, and "
            "notifications, and since the July 28, 2026 revision each request carries its own version and "
            "capabilities with no initialize handshake. Step 6, frameworks: Strands Agents, LangGraph, and CrewAI, "
            "and Amazon Bedrock AgentCore to run them; Bedrock Agents is now Agents Classic, closed to new customers.")
    six(p, [BLUE, BLUE, PURPLE, RED, GREEN, PURPLE], ["user-laptop", "memory", "database", "user", "nodes", "cloud"],
        ["Session and state", "Short and long term", "Three long-term kinds", "Control the flow", "MCP messages",
         "Frameworks"],
        [["Starts at the first turn", "Conversation history", "Agent state: ready, busy,",
          "error; preferences", "Available tools", "*Context for every turn"],
         ["Short: recent turns in the", "context window, trimmed", "Long: external store,",
          "kept across sessions", "", "*Window versus store"],
         ["Episodic: what happened", "Semantic: facts, profiles", "Procedural: rules for tasks",
          "Update in the hot path", "or in the background", "*Choose what to keep"],
         ["Loop limit per task", "Tools that need logins", "Approval before delete,",
          "send, or pay", "Hand off to a person", "*Checkpoints in code"],
         ["Request, result, error,", "notification", "July 28, 2026 revision:",
          "no initialize handshake;", "each request self-contained", "*Check the spec version"],
         ["Strands Agents, LangGraph,", "CrewAI (not built on", "LangChain)",
          "Run on AgentCore; Bedrock", "Agents is Classic now", "*Pick by control needed"]])
    p.save(OUT + "bk_ag2_building")


def responsible():
    p = Fig(1180, 610, "Building agents responsibly: failures, attack vectors, and SHIELD",
            "Six numbered cards. Step 1, real failures: Anthropic's Project Vend shop agent sold items at a loss and "
            "invented a payment account, and Replit's coding agent deleted a production database during a code "
            "freeze. Step 2, as autonomy grows, errors compound, false information spreads, hidden steps are hard to "
            "observe, and attribution gets harder. Step 3, attack vectors: hijacked planning, poisoned memory, tool "
            "chains that each look safe, tool poisoning, stored prompt injection in a database row, and a confused "
            "deputy. Step 4, SHIELD: segmentation, heuristic monitoring, integrity verification, escalation control, "
            "logging immutability, and decentralized oversight. Step 5, segment tools, data, and roles across "
            "separate servers and read-only and read-write roles, and baseline normal tool sequences to flag new "
            "ones. Step 6, design tools with least privilege, input validation, clear documentation, error handling, "
            "and audit logs, and write unambiguous numbered instructions.")
    six(p, [RED, RED, RED, BLUE, BLUE, GREEN], ["warning", "nodes", "devil", "shield", "firewall", "checklist"],
        ["Real failures", "Autonomy raises risk", "Attack vectors", "SHIELD", "Segment and baseline",
         "Design tools well"],
        [["Project Vend: sold at a", "loss, invented an account", "Replit: deleted a", "production database",
          "during a code freeze", "*Permissions matter"],
         ["Errors compound", "False information spreads", "Hidden steps are hard to",
          "observe", "Attribution gets harder", "*More steps, more risk"],
         ["Hijacked planning", "Poisoned memory", "Safe-looking tool chains",
          "Tool poisoning, stored", "injection, confused deputy", "*Attacks hide in steps"],
         ["Segmentation", "Heuristic monitoring", "Integrity verification",
          "Escalation control", "Logging immutability", "*Decentralized oversight"],
         ["Separate servers for", "data and actions", "Read-only and admin roles",
          "Baseline tool sequences", "and flag new steps", "*Limit the blast radius"],
         ["Least privilege", "Validate every input", "Document limits and inputs",
          "Handle errors, log actions", "Numbered instructions", "*Clear tools, clear prompts"]])
    p.save(OUT + "bk_ag2_responsible")


def evaluation():
    p = Fig(1180, 610, "Evaluating agents: datasets, evaluators, traces, and online checks",
            "Six numbered cards. Step 1, agents are probabilistic and use tools and memory, so tests written for "
            "deterministic software are not enough. Step 2, define metrics at design time for the final response, "
            "the plan, and the tool calls, plus system metrics such as latency and cost. Step 3, build labeled "
            "datasets of prompts and expected results, including edge cases such as a rise of exactly 20 percent. "
            "Step 4, evaluators: structured tests for right or wrong outcomes, tool-selection checks, an LLM as a "
            "judge for relevance, and people for the hardest cases. Step 5, instrument the agent so every step emits "
            "a span; OpenTelemetry traces, metrics, and logs go to a backend such as CloudWatch, which AgentCore "
            "Observability uses. Step 6, after launch, evaluate unlabeled production data with LLM judges and "
            "people, keep the labeled cases for regression tests, and keep specifications in step with the code.")
    six(p, [BLUE, BLUE, PURPLE, PURPLE, GREEN, GREEN], ["warning", "checklist", "database", "search", "logbook",
                                                        "eye"],
        ["Why it is harder", "Metrics first", "Labeled datasets", "Evaluators", "Traces with OTel",
         "Online evaluation"],
        [["Output varies by run", "Tools and memory add state", "Unit tests alone are",
          "not enough", "", "*Evaluate continuously"],
         ["Final response", "Plan and decisions", "Tool calls", "Latency and cost",
          "", "*Decide before building"],
         ["Prompt plus expected", "result per case", "Include edge cases:",
          "a rise of exactly 20%", "", "*Custom data, curated"],
         ["Structured tests", "Tool-selection checks", "LLM as a judge",
          "People for hard cases", "", "*Match evaluator to metric"],
         ["Every step is a span", "OpenTelemetry: traces,", "metrics, and logs",
          "CloudWatch backend for", "AgentCore Observability", "*Instrument from day one"],
         ["No labels in production", "LLM judges and people", "Keep labeled cases for",
          "regression tests", "Keep specs in sync", "*Watch after launch"]])
    p.save(OUT + "bk_ag2_evaluation")


if __name__ == "__main__":
    reasoning(); building(); responsible(); evaluation()
