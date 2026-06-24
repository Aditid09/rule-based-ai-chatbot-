# 📖 Documentation

Full technical documentation for the Rule-Based AI Chatbot project.

## Table of contents

1. [Overview](#overview)
2. [Core concepts](#core-concepts)
3. [Code walkthrough](#code-walkthrough)
4. [Function reference](#function-reference)
5. [Customizing the chatbot](#customizing-the-chatbot)
6. [Limitations](#limitations)
7. [FAQ](#faq)

---

## Overview

This chatbot is a **rule-based system** — one of the earliest forms of
artificial intelligence (dating back to systems like ELIZA, 1966). Instead of
learning patterns from data the way machine learning models do, it relies on
**explicitly programmed rules** written by a developer.

A rule-based system is deterministic and transparent: every response can be
traced back to the exact rule that produced it. This makes it a great
starting point for understanding control flow and decision logic before
moving on to statistical or neural approaches.

---

## Core concepts

### 1. Control flow — the continuous loop

```python
running = True
while running:
    user_input = input("You: ")
    ...
    if should_exit:
        running = False
```

The `while running:` loop is what keeps the conversation going. Each
iteration:
1. Waits for user input
2. Processes it
3. Prints a response
4. Either loops again or exits, depending on a flag

This is the same pattern used in command-line tools, game loops, and
servers — read input, process, respond, repeat.

### 2. Decision-making logic — if / elif / else

Conceptually, the chatbot's brain is:

```python
if "hello" in text:
    respond_with_greeting()
elif "joke" in text:
    tell_a_joke()
elif "bye" in text:
    say_goodbye()
    exit()
else:
    respond_with_fallback()
```

In the actual code (`chatbot.py`), this is implemented as a **loop over a
list of rule dictionaries** rather than a long chain of `elif` statements.
This is a common refactor once you have more than ~5 branches — it keeps
the logic readable and makes adding new rules trivial (just add a dict to
the list, no new code branches needed). Functionally, it behaves exactly
like an if-elif-else chain: rules are checked **in order**, and the first
match wins.

### 3. Basic AI concepts

| Concept                | How it appears here |
|--------------------------|----------------------|
| Knowledge base           | The `RULES` list — the chatbot's entire "knowledge" |
| Intent recognition       | Keyword matching approximates detecting what the user *means* |
| Fallback / default case  | `FALLBACK_RESPONSES` — handles unrecognized input gracefully |
| Non-determinism          | `random.choice()` picks among multiple valid responses, avoiding robotic repetition |
| Natural language input   | Lowercasing and substring matching is a simple form of text normalization |

---

## Code walkthrough

### `RULES` (the knowledge base)

```python
RULES = [
    {
        "name": "greeting",
        "keywords": ["hello", "hi", "hey", ...],
        "responses": ["Hey there! ...", "Hello! ...", ...],
    },
    ...
]
```

Each rule is a dictionary with:
- `name` — internal identifier for the rule
- `keywords` — list of substrings checked against user input
- `responses` — list of possible bot replies (one is chosen at random)
- `is_exit` *(optional)* — if `True`, triggers the loop to end after responding

### `get_response(user_input)`

This is the **decision engine**. It:
1. Lowercases and strips the input
2. Iterates through every rule in `RULES`
3. For each rule, checks every keyword with `if keyword in text`
4. On the first match, returns `(response, should_exit)`
5. If nothing matches after checking all rules, returns a fallback response

### `run_chatbot()`

This is the **control flow driver**. It:
1. Prints a welcome banner
2. Enters the `while running:` loop
3. Reads input, handles empty input and `Ctrl+C` gracefully
4. Calls `get_response()` and prints the result
5. Sets `running = False` when an exit rule is triggered, ending the loop

---

## Function reference

### `get_response(user_input: str) -> tuple[str, bool]`

| Parameter     | Type  | Description                          |
|----------------|-------|---------------------------------------|
| `user_input`   | `str` | Raw text typed by the user            |

**Returns:** a tuple of `(response_text: str, should_exit: bool)`

### `run_chatbot() -> None`

No parameters. Starts and manages the entire conversation loop. Returns
nothing — it runs until an exit condition is met or the user interrupts it
(`Ctrl+C`).

---

## Customizing the chatbot

### Adding a new rule

Open `chatbot.py` and add a new dictionary to the `RULES` list:

```python
{
    "name": "weather",
    "keywords": ["weather", "rain", "temperature"],
    "responses": [
        "I can't check live weather, but I hope it's sunny where you are!",
    ],
},
```

That's it — no other code needs to change. The loop in `get_response()`
automatically picks it up.

### Changing the exit keywords

Edit the `keywords` list inside the `"farewell"` rule (the one with
`"is_exit": True`).

### Making matching less strict / more strict

Currently matching is a simple substring check (`keyword in text`), so
`"hi there"` matches `"hi"`. To require whole-word matches only, you could
split `text` into words and check membership instead:

```python
words = text.split()
if keyword in words:
    ...
```

---

## Limitations

Because this is a rule-based system, it has well-known limitations:

- **No understanding of meaning** — it matches text patterns, not intent.
  `"I am not happy"` could still match a "happy" keyword if one existed.
- **No memory** — each input is processed independently; the bot does not
  recall earlier parts of the conversation.
- **No learning** — the rules never change unless a developer edits them.
- **Keyword collisions** — if two rules share a keyword, only the rule
  listed first in `RULES` will ever fire for that keyword.
- **Typos break matching** — `"helo"` won't match `"hello"` since this uses
  exact substring checks, not fuzzy matching.

These are intentional trade-offs of the rule-based approach — and exactly
why most production chatbots today combine rules with machine learning
(NLU models) for intent detection.

---

## FAQ

**Q: Why use a list of dictionaries instead of a real if-elif-else chain?**
A: Functionally they're equivalent — rules are still checked in order, first
match wins. The dictionary-list version is just easier to extend without
touching the control-flow code, which matters once you have many rules.

**Q: Can I make this chatbot use real AI/NLP?**
A: Yes — see the "Possible extensions" section in the main README. You could
swap `get_response()` for a call to a small intent-classification model.

**Q: Does this work in Python 2?**
A: No, this targets Python 3.8+ (it uses f-strings and the `tuple[str, bool]`
type hint syntax). For older Python, replace the type hint with
`typing.Tuple[str, bool]`.
