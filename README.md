# agentic-tools-test

A small local LLM with a few tools: a calculator, the date and a folder of notes.

Install [Ollama](https://ollama.com/download) and Python 3.10+, then:

```
ollama pull qwen3.5:4b
pip install -r requirements.txt
python agent.py
```

Things to try:

- What's 18.5% of 2,340?
- How many days until my Lisbon trip?
- What will the hotel and flights for Lisbon cost in total?

Each tool call is printed as it happens. Press enter on an empty line to quit.

`agent.py` is the loop. To add a tool, write a function in `tools.py` with type
hints and a docstring, and add it to `TOOLS`.

Without a GPU, expect most questions to take a minute or so.

To use another model, set the `MODEL` environment variable to its Ollama name.
