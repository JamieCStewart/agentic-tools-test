import os

import ollama

from tools import TOOLS

MODEL = os.getenv("MODEL", "qwen3.5:4b")
MAX_STEPS = 8


def call_tool(name, args):
    try:
        return TOOLS[name](**args)
    except Exception as e:
        return f"{type(e).__name__}: {e}"  # the model can read this and try again


def ask(messages):
    for _ in range(MAX_STEPS):
        reply = ollama.chat(MODEL, messages, tools=list(TOOLS.values())).message
        messages.append(reply)
        if not reply.tool_calls:
            return reply.content
        for call in reply.tool_calls:
            name, args = call.function.name, call.function.arguments
            result = call_tool(name, args)
            print(f"  {name}({args}) -> {result}")
            messages.append({"role": "tool", "tool_name": name, "content": result})
    return "Gave up: too many steps."


if __name__ == "__main__":
    messages = []
    while question := input("> "):
        messages.append({"role": "user", "content": question})
        print(ask(messages))
