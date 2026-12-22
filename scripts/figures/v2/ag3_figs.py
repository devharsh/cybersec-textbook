import os
"""Multi-agent Collaboration, Module 3: from one agent to many, designing multi-agent systems, and responsible,
evaluated, and deployed multi-agent systems (Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def why_multi():
    p = Fig(1180, 610, "From one agent to many: when context becomes the bottleneck",
            "Six numbered cards. Step 1, a refund bot gains features one at a time, refunds, shipping labels, "
            "replacements, damage reports, until one agent holds a dozen tools. Step 2, the model scores tools with "
            "logits and softmax; in the chapter's toy model, the right tool's probability falls from 0.84 with 3 "
            "tools to 0.10 with 100. Step 3, context problems: overflow, context rot, needles in a haystack, "
            "conflicts, and irrelevant text; keep an agent to a handful of tools. Step 4, split the tools by theme "
            "into specialist agents that each keep a small, clean context. Step 5, benefits: reliability, less "
            "sensitive data per agent, teams that work in parallel, and a model per agent. Step 6, costs: context "
            "passing, unexpected interactions, harder tracing, and overhead; start with one agent and keep writes "
            "single-threaded.")
    six(p, [RED, RED, RED, BLUE, GREEN, PURPLE], ["robot", "chip", "warning", "nodes", "check", "hourglass"],
        ["Feature creep", "Logits and tools", "Context problems", "Split by theme", "Benefits", "Costs"],
        [["Refunds, then shipping,", "then replacements,", "then damage reports", "One agent, a dozen tools",
          "", "*Every feature adds tools"],
         ["Softmax over tool logits", "3 tools: P = 0.84", "100 tools: P = 0.10",
          "(the chapter's toy model)", "", "*More tools, flatter odds"],
         ["Overflow and context rot", "Needle in a haystack", "Conflicting context",
          "Keep tools to a handful", "and evaluate", "*Context is the limit"],
         ["FAQ agent", "Refund and shipping agent", "Recommendation agent",
          "Damage assessment agent", "", "*Small, clean contexts"],
         ["More reliable specialists", "Less data per agent", "Teams work in parallel",
          "A model per agent", "", "*Modular by design"],
         ["Context passing is hard", "Agents interact oddly", "Tracing gets harder",
          "More overhead", "", "*Start with one agent"]])
    p.save(OUT + "bk_ag3_why_multi")


def design():
    p = Fig(1180, 610, "Designing a multi-agent system: roles, patterns, context, and decisions",
            "Six numbered cards. Step 1, specialize agents by role, with a type of tools, a task, and an access "
            "level, such as a read-only data analysis agent that critiques the others. Step 2, sequential and "
            "parallel workflows run fixed steps for simple, controllable tasks. Step 3, agents as tools let an "
            "orchestrator call only the specialists it needs. Step 4, swarms let any agent hand off to any other, "
            "for exploratory tasks, and graphs fix the paths and branches in advance for complex, conditional "
            "tasks. Step 5, context sharing depends on the pattern: passed along a workflow, returned to an "
            "orchestrator, or written to a shared blackboard, with a rule for what to summarize and what to drop. "
            "Step 6, decisions: debate rarely beats a simple vote; collaborative pooling and a hybrid with a critic "
            "agent are the course's recommendations.")
    six(p, [BLUE, BLUE, PURPLE, PURPLE, GREEN, RED], ["idcard", "checklist", "hub", "nodes", "document", "group"],
        ["Specialize by role", "Workflows", "Agents as tools", "Swarms and graphs", "Share context",
         "Make decisions"],
        [["Role, tool type, task,", "access level", "Extraction, search, fraud,",
          "tax ID, quality agents", "Read-only where possible", "*One job per agent"],
         ["Sequential: fixed order", "Parallel: independent", "steps at once",
          "Simple, controllable tasks", "", "*Predictable paths"],
         ["Orchestrator decides", "which specialist to call", "Calls only what it needs",
          "Central control", "", "*Flexible, still central"],
         ["Swarm: any agent hands", "off to any other", "Graph: paths and branches",
          "fixed in advance", "", "*Emergent versus planned"],
         ["Workflow: passed along", "Orchestrator: returned", "Blackboard: shared store",
          "Summarize, drop the rest", "", "*Context is the bottleneck"],
         ["Debate rarely beats a", "simple majority vote", "Collaborative pooling",
          "Hybrid with a critic", "agent", "*Vote, then critique"]])
    p.save(OUT + "bk_ag3_design")


def operate():
    p = Fig(1180, 610, "Running multi-agent systems responsibly: limits, threats, evaluation, and deployment",
            "Six numbered cards. Step 1, controls: usually three to ten agents, timeouts for stalled agents, a plan "
            "for one agent's error, human checkpoints, and andon cords that stop and roll back the system. Step 2, "
            "threats: every agent is an entry point, A2A agent cards can be spoofed unless signatures are checked, "
            "and attackers have split an intrusion into innocent-looking subtasks for sub-agents. Step 3, false "
            "information passes down a chain like a game of telephone; independent votes and confidence weighting "
            "help. Step 4, evaluate each agent and the whole system: outcome, reasoning, tools, memory, coordination, "
            "and resources, with ground truth, LLM judges, and people. Step 5, Strands Evals tests offline during "
            "development and AgentCore Evaluations scores production traces online or on demand. Step 6, deploy on "
            "AgentCore Runtime, connect tools with MCP and agents with A2A, keep context in AgentCore Memory and "
            "knowledge bases, and steer coding agents with steering files and specs.")
    six(p, [RED, RED, PURPLE, BLUE, BLUE, GREEN], ["gear", "devil", "group", "checklist", "search", "cloud"],
        ["Control the fleet", "Multi-agent threats", "Stop the telephone", "Evaluate two levels",
         "Offline and online", "Deploy"],
        [["Usually 3 to 10 agents", "Timeouts and retries", "Human checkpoints",
          "Andon cord: stop and", "roll back", "*Plan for failure"],
         ["Every agent is a door", "Spoofed agent cards:", "verify signatures",
          "Attacks split into", "innocent subtasks", "*Zero trust between agents"],
         ["Chain of five: 0.800", "Majority vote: 0.943", "Confidence-weighted: 0.954",
          "One agent alone: 0.801", "", "*Vote independently"],
         ["Per agent: outcome,", "reasoning, tools, memory", "System: coordination,",
          "resources, scalability", "", "*Test parts and whole"],
         ["Strands Evals: offline,", "during development", "AgentCore Evaluations:",
          "online or on demand", "", "*Feed failures back"],
         ["AgentCore Runtime", "MCP for tools, A2A for", "agents", "Memory, knowledge bases",
          "Kiro steering and specs", "*Modular and swappable"]])
    p.save(OUT + "bk_ag3_operate")


if __name__ == "__main__":
    why_multi(); design(); operate()
