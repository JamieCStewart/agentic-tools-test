# agentic-tools-test

A small local LLM with a few tools: a calculator, a day counter and a folder of notes.

You need Python 3.10+ and [llama.cpp](https://github.com/ggml-org/llama.cpp/releases)
(`winget install llama.cpp` on Windows, `brew install llama.cpp` on a Mac).
There are no Python packages to install.

Start the model in one terminal. The first run downloads about 3.5 GB:

```
llama-server -hf unsloth/Qwen3.5-4B-GGUF:Q4_K_M --port 8080 -c 16384
```

Then in another:

```
python agent.py
```

Things to try:

- What's 18.5% of 2,340?
- How many days until my Lisbon trip?
- What will the hotel and flights for Lisbon cost in total?

Each tool call is printed as it happens. Press enter on an empty line to quit.

`agent.py` is the loop. To add a tool, write a function in `tools.py` that takes
and returns strings, give it a docstring, and add it to `TOOLS`.

Without a GPU, expect most questions to take a minute or so.

To use another model, start `llama-server` with a different one.
