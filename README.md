# Larkfield support assistant — lab for module 2

An invented online lamp shop, Larkfield Lamps, wants an assistant that answers customer messages. In module 1 the
assistant learned to say "I don't know" when the shop documents are silent. In this module its answers must also be
readable by a program: the shop's helpdesk files every answer automatically, and `contract.md` says what it needs.
There is no helpdesk program in this folder; `contract.py` is that page as code and stands in for it.

- `python3 check.py` runs every check on recorded real replies and prints one line each: PASS, FAIL or KNOWN.
- `python3 ask.py "Do you deliver to Switzerland?"` asks one question (a recorded one: a new question needs a live model).
- `prompts/support.md` (from the saved step `spec` on) is the brief: role, rules, and the output contract.
- `contract.py` checks one reply against the contract; `examples/` holds two saved replies to try it on.
- `docs/` are the shop's documents, `data/orders.csv` its (invented) orders.
- `model.py` is the one door to the model; `settings.json` chooses replay (recorded real replies) or a live model.

The git tags mark the saved steps shown in the course:

- `start-broken`: the instructions ask for JSON in one casual line; six format checks fail.
- `spec`: the instructions are a written brief in `prompts/support.md`, and a contract check stands in front of every answer.
- `done`: the brief has a version and a changelog, and a check fails when the brief changes without a new note.

It still sends every shop document with every question (the size line says KNOWN); module 3 works on that.

Tasks for viewers, and a prompt that makes Claude examine you on module 2, are in `YOUR-TURN.md`.
