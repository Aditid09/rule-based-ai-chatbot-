"""
Rule-Based AI Chatbot
=====================
A simple AI chatbot that uses IF-ELSE decision logic and keyword matching
to respond to predefined user inputs. Runs in a continuous loop until the
user enters an exit command.

Key concepts demonstrated:
    - Control flow      -> while loop (continuous conversation)
    - Decision logic     -> if / elif / else branching
    - Basic AI concepts  -> intent matching, knowledge base, fallback handling

Author: Aditi Dahiwade
"""

import random
from datetime import datetime

# ---------------------------------------------------------------------------
# KNOWLEDGE BASE
# ---------------------------------------------------------------------------
# Each rule maps a list of trigger keywords to a list of possible responses.
# This list acts as the chatbot's "knowledge base" -- everything it knows
# how to respond to. Order matters: rules are checked top to bottom and the
# FIRST keyword match wins.

RULES = [
    {
        "name": "greeting",
        "keywords": ["hello", "hi", "hey", "howdy", "sup", "greetings",
                     "good morning", "good evening"],
        "responses": [
            "Hey there! I'm BotBrain, a rule-based AI. How can I help?",
            "Hello! Great to meet you. What would you like to know?",
            "Hi! I'm here and ready to chat.",
        ],
    },
    {
        "name": "name_query",
        "keywords": ["your name", "who are you", "what are you called", "introduce"],
        "responses": [
            "I'm BotBrain -- a chatbot powered entirely by if-else logic. "
            "No neural networks, just rules!",
        ],
    },
    {
        "name": "capabilities",
        "keywords": ["what can you do", "help", "capabilities", "features",
                     "how do you work"],
        "responses": [
            "I can:\n"
            "  - Answer greetings\n"
            "  - Tell jokes\n"
            "  - Share the current time\n"
            "  - Answer questions about myself\n"
            "  - Or just chat!\n"
            "I work using keyword matching + if-else decision trees.",
        ],
    },
    {
        "name": "joke",
        "keywords": ["joke", "funny", "laugh", "humor", "make me laugh"],
        "responses": [
            "Why did the programmer quit his job? Because he didn't get arrays.",
            "I told my computer I needed a break -- now it won't stop sending "
            "me KitKat ads.",
            "Why do Java developers wear glasses? Because they don't C#.",
        ],
    },
    {
        "name": "time_query",
        "keywords": ["time", "what time", "current time", "clock"],
        # Computed dynamically below, not stored as a static string.
        "responses": None,
    },
    {
        "name": "wellbeing",
        "keywords": ["how are you", "how do you feel", "are you okay",
                     "you good", "you doing"],
        "responses": [
            "I'm running smoothly -- all if-else branches evaluated without errors!",
            "Feeling great! My logic gates are fully operational.",
            "100% uptime today. Thanks for asking!",
        ],
    },
    {
        "name": "farewell",
        "keywords": ["bye", "goodbye", "exit", "quit", "see you", "later",
                     "farewell", "cya"],
        "responses": [
            "Goodbye! Thanks for chatting. Ending the session now.",
            "See you later! Come back anytime.",
            "Farewell! Closing the conversation loop.",
        ],
        "is_exit": True,
    },
]

FALLBACK_RESPONSES = [
    "Hmm, I don't have a rule for that yet. Try asking me something else!",
    "My if-else tree doesn't cover that input. Try: greetings, jokes, "
    "or asking the time.",
    "No matching keyword found. I'm rule-based, so I only know what "
    "I've been taught!",
]


# ---------------------------------------------------------------------------
# DECISION LOGIC
# ---------------------------------------------------------------------------
def get_response(user_input: str) -> tuple[str, bool]:
    """
    Core decision-making function.

    Loops through every rule in the knowledge base and checks whether any
    of its keywords appear in the user's (lowercased) message. The first
    rule that matches wins -- this is the if-elif-else chain in action,
    expressed as a loop for maintainability.

    Returns:
        (response_text, should_exit)
    """
    text = user_input.lower().strip()

    for rule in RULES:
        for keyword in rule["keywords"]:
            if keyword in text:
                # --- Decision branch: rule matched ---
                if rule["name"] == "time_query":
                    response = f"The current time is {datetime.now().strftime('%H:%M:%S')}."
                else:
                    response = random.choice(rule["responses"])

                should_exit = rule.get("is_exit", False)
                return response, should_exit

    # --- Decision branch: no rule matched (default / else case) ---
    return random.choice(FALLBACK_RESPONSES), False


# ---------------------------------------------------------------------------
# CONTINUOUS LOOP (the "while running" control flow)
# ---------------------------------------------------------------------------
def run_chatbot() -> None:
    """Starts the chatbot's main conversation loop."""
    print("=" * 55)
    print(" BotBrain -- Rule-Based AI Chatbot")
    print(" Type 'bye', 'exit', or 'quit' to end the conversation.")
    print("=" * 55)

    running = True
    while running:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Session interrupted. Goodbye!")
            break

        if not user_input:
            print("Bot: Please type something!")
            continue

        response, should_exit = get_response(user_input)
        print(f"Bot: {response}")

        if should_exit:
            running = False  # breaks the while loop -> exits gracefully


if __name__ == "__main__":
    run_chatbot()
