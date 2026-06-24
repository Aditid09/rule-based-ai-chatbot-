# 🤖 Rule-Based AI Chatbot

A simple **rule-based AI chatbot** built in Python that responds to predefined
user inputs using `if-elif-else` decision logic and keyword matching. It runs
in a **continuous loop** until the user types an exit command.

This project is designed as a learning exercise in foundational AI and
programming concepts — no machine learning, no external APIs, just clean
control flow and decision logic.

---

## 📌 Key requirements covered

- ✅ Handles greetings, info queries, and exit commands
- ✅ Uses `if / elif / else` logic to decide responses
- ✅ Runs in a continuous loop until the user exits
- ✅ Falls back gracefully when no rule matches

## 🧠 Skills demonstrated

| Skill                  | Where it shows up in the code                                   |
|-------------------------|------------------------------------------------------------------|
| Control flow            | `while running:` loop in `run_chatbot()`                         |
| Decision-making logic   | `if keyword in text:` chain inside `get_response()`               |
| Basic AI concepts       | Knowledge base (`RULES`), intent matching, fallback handling     |

---

## 📂 Project structure

```
rule-based-ai-chatbot/
├── chatbot.py              # Main chatbot program (run this)
├── README.md               # You are here
├── LICENSE                  # MIT License
├── requirements.txt         # Dependencies (none — stdlib only)
├── .gitignore
└── docs/
    ├── DOCUMENTATION.md      # Full technical documentation
    └── ARCHITECTURE.md       # How the decision logic works, with diagrams
```

---

## 🚀 Getting started

### Prerequisites
- Python 3.8 or higher (no external libraries needed)

### Run it

```bash
git clone https://github.com/<your-username>/rule-based-ai-chatbot.git
cd rule-based-ai-chatbot
python3 chatbot.py
```

### Example session

```
=======================================================
 BotBrain -- Rule-Based AI Chatbot
 Type 'bye', 'exit', or 'quit' to end the conversation.
=======================================================

You: hello
Bot: Hey there! I'm BotBrain, a rule-based AI. How can I help?

You: tell me a joke
Bot: Why did the programmer quit his job? Because he didn't get arrays.

You: what time is it
Bot: The current time is 14:32:07.

You: bye
Bot: Goodbye! Thanks for chatting. Ending the session now.
```

---

## ✨ Supported intents

| Try saying...                          | Intent         |
|-----------------------------------------|----------------|
| `hi`, `hello`, `hey`                    | Greeting       |
| `what is your name`, `who are you`      | Identity       |
| `what can you do`, `help`               | Capabilities   |
| `tell me a joke`                        | Joke           |
| `what time is it`                       | Time           |
| `how are you`                           | Wellbeing      |
| `bye`, `exit`, `quit`                    | Exit           |
| *(anything else)*                       | Fallback       |

---

## 🛠 How it works (short version)

1. The program enters a `while` loop and keeps asking for input.
2. Each message is lowercased and checked against a list of **rules** —
   each rule has a set of trigger keywords and a pool of responses.
3. The **first rule whose keyword is found** in the message wins, and a
   random response from its pool is returned.
4. If no rule matches, a **fallback** response is returned instead.
5. If the matched rule is the exit rule, the loop variable is set to
   `False` and the program ends gracefully.

For the full breakdown (with diagrams), see [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).
For detailed code documentation, see [`docs/DOCUMENTATION.md`](docs/DOCUMENTATION.md).

---

## 🗺 Possible extensions

- [ ] Add a GUI using Tkinter or a web frontend (Flask/Streamlit)
- [ ] Load rules from a JSON/YAML file instead of hardcoding them
- [ ] Add fuzzy matching (e.g. `difflib`) for typo tolerance
- [ ] Log conversations to a file
- [ ] Add unit tests with `pytest`

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

## 🙋 Author

Aditi Dahiwade — [LinkedIn](https://linkedin.com/in/aditi-dahiwade-7a20b3408)
