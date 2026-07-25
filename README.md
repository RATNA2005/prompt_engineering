# Prompt Engineering Techniques

An educational repository compiling essential prompting methodologies. Demonstrates Zero-shot, One-shot, Few-shot in-context learning, Persona/Role-based scripting, and Structured Output parsing.

## Key Concepts Learned
- **Zero-shot completions vs. One-shot and Few-shot in-context examples**
- **Persona crafting for specific targeted domains**
- **Enforcing schema formatting dynamically**

## File Directory Walkthrough
- **[zero.py](zero.py)**: Zero-shot prompt styling requesting translations.
- **[one.py](one.py)**: One-shot prompt offering a singular example.
- **[few.py](few.py)**: Few-shot prompting presenting a list of translation examples.
- **[role.py](role.py)**: Role-based prompting assuming an expert persona.
- **[structured.py](structured.py)**: JSON output prompting for structured schema parsing.

## Prerequisites & Installation
Make sure you have Python installed, then install the required dependencies:
```bash
pip install groq python-dotenv
```

## Setup & How to Run
1. Configure your `.env` environment file if needed (e.g. `GROQ_API_KEY`, `HF_API_KEY`).
2. Launch the script using the following command(s):
   ```bash
   python zero.py
   ```
   ```bash
   python one.py
   ```
   ```bash
   python few.py
   ```
   ```bash
   python role.py
   ```
   ```bash
   python structured.py
   ```
