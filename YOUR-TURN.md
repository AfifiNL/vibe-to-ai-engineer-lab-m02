# Your turn — module 2

Everything here runs on recorded answers: no key, no bill. Open this folder in the Claude app's Code tab and type the
prompts as written. "Saved steps" are git tags: `start-broken`, `spec` and `done`. Ask Claude to go to one ("Check out
the tag spec").
This page lives in the latest version of the lab (`main`): after a visit to a saved step, ask "Check out main" to see
it again. New to code folders? The module 1 lab has a page for you, `START-HERE.md`.

## The module task

**In the lab.** Change one word of the brief and watch the checks notice. Use the last saved step, `done`: at the
earlier steps the lab cannot yet tell a changed brief from a missing recording.

    Check out the tag done. In prompts/support.md, change the word warm to kind. Then run python3 check.py and show the output exactly as printed.

Guess first which lines will say FAIL. Then read the first line: it says the brief changed after its note. Six more
lines fail too, with "no recorded reply for this exact prompt": the lab replays answers that were recorded for the
exact brief, and it has none for yours. The other lines are not printed. Put the brief back:

    Discard the change to prompts/support.md and run python3 check.py again.

**On your own app.** Open your prompt. Mark every line as a rule (a program or a colleague could check it) or a wish
("be helpful", "be accurate", "be warm"). Rewrite one wish as a rule. Then write down the exact shape of a good
answer, in plain words, the way `contract.md` does, and check three real answers of your app against it by hand.

## More, lesson by lesson

1. *Lesson 1.* At any saved step, ask: "List the eight files in docs/ with their size in characters and each one's
   share of the total. Do not run check.py." Then pick a customer question from `questions.json` and say which files
   it needs. For your own app: what share of the text you send does a typical question need?
2. *Lesson 2.* Ask: "Run git show spec:prompts/support.md and show the output exactly as printed." Then: "Which
   lines of that brief does checks.py test at the tag done, and which lines does nothing test?" Compare its list
   with your own marks.
3. *Lesson 3.* Go to the saved step `spec` and check the two saved replies:
   `python3 contract.py examples/fenced-reply.txt` and `python3 contract.py examples/plain-reply.txt`. Then ask:
   "Copy examples/plain-reply.txt to examples/my-reply.txt, change shipping to Shipping in the copy, run python3
   contract.py examples/my-reply.txt, and then delete the copy." Read the reason the check gives.
4. *Lesson 4.* Ask: "Show the full diff of assistant.py and prompts/support.md between the tags start-broken and
   spec." Find the one line that asks for plain JSON. Then run the checks at `start-broken`, at `spec` and at `done`,
   and count the lines that say PASS each time.

## The examiner

Paste this into the Chat tab of the Claude app. It asks, you answer, it marks.

    You are examining me on module 2 of a course on making AI prototypes production-ready. Ask me five questions,
    one at a time, and wait for my answer each time. Cover: what a context window is and why sending more text is
    not the same as giving the model more knowledge; the difference between a wish and a rule in a system prompt,
    with an example of each; what structured output and a schema are; why model output is treated as untrusted
    input and checked before anything acts on it, even when an API promises the shape; why a prompt gets a version
    number and a changelog. After each answer, say in two sentences what was right and what was missing. Do not
    give the full answer until I have tried. At the end, give me a mark out of five and the one idea I should
    review. Use plain words.
