# 🏗 Architecture

This document explains the internal decision-making flow of the chatbot
using diagrams. GitHub renders Mermaid diagrams natively in Markdown, so
these will display as flowcharts when viewed on GitHub.

## High-level flow

```mermaid
flowchart TD
    A[Start program] --> B[Print welcome banner]
    B --> C[while running == True]
    C --> D[Read user input]
    D --> E{Input empty?}
    E -- yes --> F[Ask user to type something]
    F --> C
    E -- no --> G[Lowercase + strip input]
    G --> H[get_response]
    H --> I[Print bot response]
    I --> J{should_exit?}
    J -- yes --> K[running = False]
    J -- no --> C
    K --> L[End program]
```

## Decision logic inside `get_response()`

```mermaid
flowchart TD
    A[Receive user_input] --> B[text = lowercase, strip]
    B --> C{For each rule in RULES}
    C --> D{Any keyword in text?}
    D -- match --> E[Pick random response from rule]
    E --> F{Is this the exit rule?}
    F -- yes --> G[Return response, True]
    F -- no --> H[Return response, False]
    D -- no match --> C
    C -- no rules left --> I[Return random fallback, False]
```

## Rule structure

Each entry in `RULES` follows this shape:

```mermaid
classDiagram
    class Rule {
        +str name
        +list~str~ keywords
        +list~str~ responses
        +bool is_exit
    }
```

- `name` — identifies the rule internally
- `keywords` — substrings checked against user input (case-insensitive)
- `responses` — pool of possible replies; one is chosen at random
- `is_exit` — optional flag; when `True`, ends the conversation loop

## Why order matters

Rules are evaluated **top to bottom**, and the first match wins — exactly
like a real `if / elif / else` chain. If two rules could both match the
same input, whichever appears earlier in the `RULES` list takes priority.

```mermaid
flowchart LR
    subgraph RULES list
        R1[Rule 1: greeting] --> R2[Rule 2: name_query]
        R2 --> R3[Rule 3: capabilities]
        R3 --> R4[Rule 4: joke]
        R4 --> R5[Rule 5: time_query]
        R5 --> R6[Rule 6: wellbeing]
        R6 --> R7[Rule 7: farewell - exit]
        R7 --> FB[Fallback if nothing matched]
    end
```

## State machine view of the conversation

```mermaid
stateDiagram-v2
    [*] --> Listening
    Listening --> Listening: input matched a non-exit rule
    Listening --> Listening: no rule matched (fallback)
    Listening --> Ended: input matched exit rule
    Ended --> [*]
```
