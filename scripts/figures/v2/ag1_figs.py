import os
"""Agentic AI Essentials, Module 1: from LLMs to agents, responsible agents and evaluation, and orchestration
patterns, MCP, and the framework landscape (Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def steps():
    p = Fig(1180, 610, "How an AI agent works: five steps from request to result",
            "Six numbered cards. Step 1, understand: the model reads the request, for example reschedule my meetings "
            "for today because I have a critical ticket. Step 2, generate a plan: break the goal into steps, often "
            "with chain-of-thought and ReAct prompting. Step 3, identify resources: pick the tools, APIs, and data "
            "the plan needs, such as a directory lookup, a date tool, the calendar, and the rescheduling policy. "
            "Step 4, execute: call the tools one at a time and read each result before the next step. Step 5, "
            "overcome obstacles: retry after throttling, ask for missing permissions, or ask the user when data is "
            "missing. Step 6, the result: two meetings moved, and an email drafted for the meeting the user does not "
            "own, for the user to review.")
    six(p, [BLUE, BLUE, PURPLE, PURPLE, RED, GREEN], ["user-laptop", "checklist", "search", "gear", "warning", "check"],
        ["Understand", "Generate a plan", "Identify resources", "Execute", "Overcome obstacles", "Result"],
        [["Read the request and goal", "Reschedule my meetings", "for today: I have a", "critical ticket", "",
          "*What does the user want?"],
         ["Break the goal into steps", "Chain-of-thought and ReAct", "Who is the user? What is",
          "today? Which meetings?", "Who may move each one?", "*A plan, then revise it"],
         ["Tools, APIs, and data", "Directory lookup, date tool", "Calendar API, policy", "document, email draft",
          "", "*Only what the plan needs"],
         ["Call one tool at a time", "Read each result first", "Move the meetings you own",
          "Draft an email for the rest", "", "*Act, observe, repeat"],
         ["Throttling: wait and retry", "Missing permission: ask", "Missing data: ask the user",
          "Too many retries: stop", "and hand off to a person", "*Retry within limits"],
         ["Two meetings moved", "One email drafted for", "the owner to review", "A short summary of what",
          "was done and what was not", "*Report, do not hide"]])
    p.save(OUT + "bk_ag1_steps")


def responsible():
    p = Fig(1180, 610, "Responsible agents: risks, autonomy, human checkpoints, and evaluation",
            "Six numbered cards. Step 1, agent-specific risks: the multiplier effect, where one bad decision "
            "spreads across many automated actions, false information acted on, and attacks such as prompt "
            "injection against agents with broad tool access. Step 2, risk is likelihood times severity, scored for "
            "each action the agent can take. Step 3, autonomy is a spectrum from a person approving every action to "
            "an agent acting alone, and higher stakes call for less autonomy. Step 4, bring a person in for "
            "irreversible or high-stakes actions, low confidence, retries past a threshold, or rules that require "
            "review. Step 5, security basics: authenticate every client, sandbox tool execution, least-privilege "
            "roles, a fixed allowed order of tool calls, and monitoring for tool definition drift. Step 6, evaluate "
            "at three levels: system metrics such as latency and cost, task metrics such as success, completion, "
            "and human intervention rates, and tool metrics such as selection, parameter, and call success rates.")
    six(p, [RED, RED, PURPLE, PURPLE, BLUE, GREEN], ["warning", "checklist", "gear", "user", "lock", "search"],
        ["Agent risks", "Likelihood x severity", "Spectrum of autonomy", "Human checkpoints", "Security basics",
         "Evaluate three levels"],
        [["Multiplier effect: one bad", "decision, many actions", "False information acted on",
          "Attacks: prompt injection", "via broad tool access", "*Actions raise the stakes"],
         ["Score each action 1 to 3", "Read a calendar: 2 x 1", "Issue a refund: 3 x 3",
          "Low: act; middle: confirm", "High: a person decides", "*Score actions, not agents"],
         ["Person approves each step", "Person approves some steps", "Person monitors",
          "Agent acts alone", "", "*Higher stakes, less autonomy"],
         ["Irreversible or high stakes", "Low confidence", "Retries past a threshold",
          "Rules that require review", "", "*Design checkpoints in"],
         ["Authenticate every client", "Sandbox tool execution", "Least-privilege roles",
          "Fixed allowed call order", "Watch tool definitions", "*Same on any framework"],
         ["System: latency, cost", "Task: success, completion,", "human intervention rate",
          "Tool: selection, parameter,", "and call success rates", "*Log traces, then measure"]])
    p.save(OUT + "bk_ag1_responsible")


def orchestration():
    p = Fig(1180, 610, "Orchestration patterns, MCP, and where agents run",
            "Six numbered cards. Step 1, a single agent has its own tools and knowledge bases and talks to the user. "
            "Step 2, an orchestrator, or supervisor, agent splits a request into subtasks, sends each to a "
            "specialist agent, and combines the answers; the specialists' descriptions guide its choice. Step 3, in "
            "the decentralized pattern a router hands the conversation to one specialist, which answers the user "
            "directly. Step 4, without a shared protocol, N applications and M tools need N times M custom "
            "connectors, for example 10 by 20 is 200. Step 5, with the Model Context Protocol each application runs "
            "a client and each tool runs one server, so 10 plus 20 is 30 components. Step 6, frameworks and "
            "platforms: low-code tools such as Amazon Quick, code-first frameworks such as Strands Agents, "
            "LangGraph, and CrewAI, and Amazon Bedrock AgentCore to run agents built with any of them.")
    six(p, [BLUE, BLUE, BLUE, RED, GREEN, PURPLE], ["robot", "hub", "router", "warning", "nodes", "cloud"],
        ["Single agent", "Orchestrator", "Router", "N x M connectors", "MCP: N + M", "Frameworks, platforms"],
        [["One agent, its tools,", "and knowledge bases", "Talks to the user", "Enough for most tasks",
          "", "*Start here"],
         ["Supervisor splits the task", "Specialists do subtasks", "Supervisor combines answers",
          "Agent descriptions guide", "its choices", "*Central control"],
         ["Router picks a specialist", "Specialist answers the", "user directly", "No match: hand to a person",
          "", "*Hand off, do not relay"],
         ["Every app needs its own", "connector to every tool", "10 apps x 20 tools", "= 200 connectors",
          "", "*Custom glue does not scale"],
         ["Each app runs a client", "Each tool runs a server", "10 + 20 = 30 components",
          "Tools work in any host", "", "*Build a tool once"],
         ["Low code: Amazon Quick", "Code first: Strands Agents,", "LangGraph, CrewAI",
          "Run and operate: Amazon", "Bedrock AgentCore", "*Pick by control needed"]])
    p.save(OUT + "bk_ag1_orchestration")


if __name__ == "__main__":
    steps(); responsible(); orchestration()
