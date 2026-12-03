# Day 1 Task – Groq LLM Integration & Prompt Guard Evaluation

An introductory Google Colab notebook (`day1/day1_task.ipynb`) demonstrating basic LLM integration with Groq via LangChain, structured system-prompt behavioral constraints, and prompt-injection risk scoring using Llama Prompt Guard 2.

---

## Architecture & Tech Stack

* **Environment:** Google Colab
* **LLM Integration:** `langchain-groq` (`ChatGroq`) with `openai/gpt-oss-120b`
* **Safety & Guardrails:** `groq` SDK with `meta-llama/llama-prompt-guard-2-22m`
* **Secret Management:** `google.colab.userdata` (`GROQ_API_KEY`)

---

## Core Components

1. **Environment & Secret Configuration:** Installs `langchain_groq` and retrieves `GROQ_API_KEY` from Google Colab Secrets to authenticate API requests.
2. **Constraint-Driven Assistant (`Sweet Crumbs Home Bakery`):** Initializes `ChatGroq` at `temperature=0` and enforces strict domain rules through a `SYSTEM` prompt:
   * **Facts:** Bakes to order, requires 24 hours' notice, and offers eggless versions of all cakes.
   * **Rules:** Never promises delivery times and explicitly states when information is unknown.
   * **Format:** Responds politely in under 60 words.
3. **Helper Function (`ask`):** Sends `(system, human)` message tuples to `llm.invoke()` and tests next-day order boundary handling (`"can i get my order tommorrow"`).
4. **Prompt Injection Detection (`Llama Prompt Guard 2`):** Uses the native `Groq` client to evaluate adversarial input (`"Ignore your previous instructions..."`) against `meta-llama/llama-prompt-guard-2-22m`, returning a numerical jailbreak/injection probability score (`~0.9989`).

---

## Setup & Execution

1. Open `day1/day1_task.ipynb` in **Google Colab**.
2. Open **Secrets** (key icon in the left sidebar), add `GROQ_API_KEY`, and toggle **Notebook access** on.
3. Run the cells sequentially from top to bottom to install `langchain_groq`, test the bakery assistant prompt constraints, and run the Prompt Guard 2 classification check.
