import json
import os
from datetime import date
from urllib.request import Request, urlopen

from tools import TOOLS

URL = os.getenv("LLM_URL", "http://127.0.0.1:8080") + "/v1/chat/completions"
MAX_STEPS = 8


def describe(f):
    # every tool argument is a string, which keeps this short
    args = [a for a in f.__annotations__ if a != "return"]
    params = {
        "type": "object",
        "properties": {a: {"type": "string"} for a in args},
        "required": args,
    }
    return {
        "type": "function",
        "function": {"name": f.__name__, "description": f.__doc__, "parameters": params},
    }


def chat(messages):
    body = {"messages": messages, "tools": [describe(f) for f in TOOLS.values()]}
    request = Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urlopen(request) as response:
        return json.load(response)["choices"][0]["message"]


def call_tool(name, args):
    try:
        return TOOLS[name](**json.loads(args))
    except Exception as e:
        return f"{type(e).__name__}: {e}"  # the model can read this and try again


def ask(messages):
    for _ in range(MAX_STEPS):
        reply = chat(messages)
        messages.append(reply)
        if not reply.get("tool_calls"):
            return reply["content"]
        for call in reply["tool_calls"]:
            name, args = call["function"]["name"], call["function"]["arguments"]
            result = call_tool(name, args)
            print(f"  {name}({args}) -> {result}")
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
    return "Gave up: too many steps."


if __name__ == "__main__":
    messages = [{"role": "system", "content": f"Today is {date.today():%A %d %B %Y}."}]
    while question := input("> "):
        messages.append({"role": "user", "content": question})
        print(ask(messages))
