"""Larkfield support assistant, version 2: the prompt is a written specification in prompts/support.md.

It still pastes every shop document into every question (module 3 fixes that), but it may now say it does not know.
"""
from pathlib import Path

import contract
import model

DOCS = Path(__file__).parent / "docs"

PROMPT_FILE = Path(__file__).parent / "prompts" / "support.md"
VERSION, SYSTEM = PROMPT_FILE.read_text().split("---\n", 1)          # the header line says which version this is
VERSION = VERSION.split(":", 1)[1].strip()


def build_prompt(question):
    everything = "\n\n".join(f"<document name=\"{p.name}\">\n{p.read_text()}</document>" for p in sorted(DOCS.glob("*.md")))
    messages = [{"role": "user", "content": f"Here is everything about our shop:\n\n{everything}\n\nCustomer question: {question}"}]
    return SYSTEM, messages


def answer(question):
    system, messages = build_prompt(question)
    return model.ask(system, messages)


# What the helpdesk receives. Every reply passes the contract check first; one that fails never reaches the helpdesk,
# and a safe hand-over to a colleague goes instead. (The checks in checks.py test this on recorded questions; this is
# the same check, in front of every live answer.)
SAFE = {"answer": "Thank you for your message. A colleague will reply to you by email.", "category": "other", "needs_human": True, "sources": []}


def reply(question):
    raw = answer(question)
    data, problem = contract.read(raw)
    if data is None:
        return dict(SAFE), f"(rejected by the contract check: {problem}; a colleague takes over)"
    return data, "(passed the contract check)"
