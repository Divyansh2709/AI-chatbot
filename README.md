# 🤖 Rule-Based AI Chatbot

## 📌 Project Overview

This project is a **Rule-Based AI Chatbot** built using pure Python. It simulates basic human interaction through programmatic decision-making — no machine learning, no neural networks. Just clean control flow and logic.

The chatbot follows the **IPO Model** (Input → Process → Output) and uses a dictionary-based knowledge base for fast, deterministic responses.

---

## 🎯 Goal

Build a simple chatbot that responds to predefined user inputs using if-else logic running inside a continuous loop.

---

## ✅ Key Requirements

| Requirement | Description |
|---|---|
| **Input Loop** | Continuous `while True` cycle — keeps the bot alive |
| **Sanitization** | Handles uppercase, lowercase, and extra spaces via `.lower().strip()` |
| **Knowledge Base** | Dictionary with 20+ predefined intents |
| **Fallback** | Default response when input is not recognized |
| **Exit Strategy** | Clean `break` command via `quit`, `exit`, or `q` |

---

## 🧠 Key Concepts

### IPO Model
The chatbot is structured around three phases:
- **Input** — Raw text is collected from the user and sanitized
- **Process** — Cleaned input is matched against the knowledge base
- **Output** — A response is generated and printed; the loop continues

### Why Dictionary over If-Elif?
The chatbot uses a Python dictionary for intent matching instead of a chain of `if-elif` statements.

| Approach | Time Complexity | Scalability |
|---|---|---|
| If-Elif Ladder | O(n) — slows with every new rule | Poor |
| Dictionary Lookup | O(1) — instant regardless of size | Excellent |

Using `responses.get(user_input, fallback)` handles both the lookup and the fallback in a single atomic operation.

### The Two Minds of AI
This project focuses on **System 2 — The Engineer (Deterministic)**:
- Every output is predictable and traceable
- Zero hallucination risk — 100% hard-coded responses
- Forms the "white box" layer used in real-world AI guardrails

---

## 🗂️ Project Structure

```
Chatbot/
│
├── chatbot.py      # Main chatbot script
└── README.md       # Project documentation
```

---

## ▶️ How to Run

Make sure Python is installed, then open a terminal in the project folder and run:

```bash
python chatbot.py
```

---

## 💬 Sample Interactions

```
You: hello
DecodBot: Hello! I'm DecodBot 🤖. How can I help you today?

You: what is ai
DecodBot: Artificial Intelligence is the simulation of human intelligence
          in machines programmed to think and learn.

You: joke
DecodBot: Why do programmers prefer dark mode? Because light attracts bugs! 🐛

You: unknown stuff
DecodBot: I don't understand that yet. Type 'help' to see what I can respond to.

You: quit
DecodBot: Loop terminated. Session ended. Goodbye! 👋
```

---

## 🔑 Supported Intents

| Input | Category |
|---|---|
| `hello`, `hi`, `hey` | Greetings |
| `who are you`, `what are you` | Identity |
| `what can you do`, `help` | Capabilities |
| `what is ai`, `what is machine learning`, `what is deep learning` | AI Knowledge |
| `difference between ai and ml` | AI Knowledge |
| `what is decodelabs`, `what is project 1` | DecodeLabs Context |
| `joke`, `tell me a joke` | Fun |
| `thanks`, `thank you`, `bye`, `goodbye` | Farewells |
| `quit`, `exit`, `q` | Exit Commands |

---

## 🛠️ Skills Demonstrated

- Control flow and decision-making logic
- Input sanitization and normalization
- Dictionary-based O(1) lookup
- Infinite loop with a clean exit strategy
- Basic AI concepts (rule-based vs probabilistic systems)

---