import os
"""Building with Agents, Module 5: coding agents, AgentOps, and the risks of AI-generated code; spec-driven
development, agent skills, and deploying to AgentCore Runtime (Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def agentops():
    p = Fig(1180, 610, "Coding agents and AgentOps: tools, architecture, maturity, and risk",
            "Six numbered cards. Step 1, coding assistance moved from line completion to agents that plan, edit many "
            "files, run commands, and verify; Kiro, Claude Code, and OpenAI Codex write code, while Amazon Quick "
            "builds apps without code. Step 2, the Well-Architected Agentic AI Lens addresses five traits, agents "
            "reason, act, are stochastic, collaborate, and remember, across the six pillars. Step 3, seven operational "
            "practice areas run from agent setup and prompt lifecycle to observability, testing, and recovery, with "
            "maturity from initial to optimized. Step 4, a Stanford study found people with an AI assistant wrote "
            "less secure code yet were more confident it was secure. Step 5, assistants can claim tests passed "
            "without running them or write tests that assert the bug; in the chapter's example, three weak tests pass "
            "and the requirement test fails. Step 6, mitigations: preview diffs, reversible operations, sandboxes, "
            "redaction, scanning, human approval, and running the tests yourself.")
    six(p, [BLUE, PURPLE, PURPLE, RED, RED, GREEN], ["code", "checklist", "gear", "warning", "bug", "shield"],
        ["Coding agents", "Agentic AI Lens", "AgentOps maturity", "False confidence", "Test hallucinations",
         "Mitigations"],
        [["Plan, edit, run, verify", "Kiro, Claude Code, Codex:", "source code", "Amazon Quick: apps",
          "without code", "*Match tool to user"],
         ["Agents reason, act, are", "stochastic, collaborate,", "and remember", "Six Well-Architected",
          "pillars apply", "*Design for all five"],
         ["Seven practice areas:", "setup to recovery", "Five levels: initial,", "emerging, defined,",
          "proactive, optimized", "*Living runbooks and tests"],
         ["Stanford study (CCS 2023):", "less secure code with", "an AI assistant", "Yet more confident",
          "it was secure", "*Trust, then verify"],
         ["Claims tests passed", "Asserts the bug", "Over-mocks, weak asserts",
          "Example: 3 weak tests pass,", "requirement test fails", "*Run tests yourself"],
         ["Preview every diff", "Reversible operations", "Sandbox; redact secrets",
          "Scan code; human approval", "Test from requirements", "*You are the quality gate"]])
    p.save(OUT + "bk_ag5_agentops")


def build_deploy():
    p = Fig(1180, 610, "From spec to service: requirements, design, tasks, skills, and AgentCore Runtime",
            "Six numbered cards. Step 1, write requirements in EARS form, such as WHEN an order total is at least 100 "
            "dollars, THE system SHALL apply a 10 percent discount, so each one is testable. Step 2, a technical "
            "design document traces every requirement to components, data, interfaces, and decisions. Step 3, a task "
            "list breaks the design into ordered, reviewable steps, each with a test, and the developer approves "
            "each one. Step 4, agent skills are folders with a SKILL.md file; the agent sees only names and "
            "descriptions until a request needs a skill, and in the chapter's example the always-on summary is 21 "
            "words against 444 for all bodies. Step 5, to deploy, wrap the agent in an entrypoint with "
            "BedrockAgentCoreApp, then configure and launch it with the starter toolkit to get an AgentCore Runtime "
            "endpoint. Step 6, applications call invoke_agent_runtime with a session ID, and the specification is "
            "kept in step with every change.")
    six(p, [BLUE, BLUE, BLUE, PURPLE, GREEN, GREEN], ["document", "checklist", "logbook", "memory", "cloud", "server"],
        ["EARS requirements", "Design document", "Task list", "Agent skills", "Package and launch", "Invoke and maintain"],
        [["WHEN total >= 100,", "THE system SHALL apply", "10% off", "Ubiquitous, event, state,",
          "optional, unwanted", "*Testable sentences"],
         ["Trace each requirement", "to components, data,", "and interfaces",
          "Record the decisions", "", "*Why, not just what"],
         ["Ordered, small steps", "Each with a test", "Review, then approve",
          "Do not skip ahead", "", "*Developer stays in charge"],
         ["Folder with SKILL.md", "Names and descriptions", "always loaded: 21 words",
          "Bodies on demand: 444", "Strands AgentSkills plugin", "*Lean context"],
         ["BedrockAgentCoreApp", "@app.entrypoint", "Starter toolkit:",
          "configure, then launch", "", "*Notebook to endpoint"],
         ["invoke_agent_runtime", "with a session ID", "Clean up when done",
          "Update the spec with", "every change", "*Specs stay current"]])
    p.save(OUT + "bk_ag5_build_deploy")


if __name__ == "__main__":
    agentops(); build_deploy()
