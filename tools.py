import ast
import operator
from datetime import date, datetime
from pathlib import Path

NOTES = Path(__file__).parent / "notes"
OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
}


def calculate(expression: str) -> str:
    """Work out an arithmetic expression using + - * / and brackets, e.g. (3 + 4) * 2"""

    def walk(node):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.UnaryOp):
            return OPS[type(node.op)](walk(node.operand))
        if isinstance(node, ast.BinOp):
            return OPS[type(node.op)](walk(node.left), walk(node.right))
        raise ValueError("only + - * / and brackets are supported")

    return str(walk(ast.parse(expression, mode="eval").body))


def current_time() -> str:
    """Get today's date and the current time"""
    return datetime.now().strftime("%A %d %B %Y, %H:%M")


def days_until(day: str) -> str:
    """Count the days from today until a date, given as YYYY-MM-DD"""
    return str((date.fromisoformat(day) - date.today()).days)


def list_notes() -> str:
    """List the names of the user's notes"""
    return "\n".join(sorted(p.stem for p in NOTES.glob("*.md")))


def read_note(name: str) -> str:
    """Read one of the user's notes. Use list_notes first to find its name"""
    if name not in list_notes().splitlines():
        raise ValueError(f"no note called {name}")
    return (NOTES / f"{name}.md").read_text(encoding="utf-8")


TOOLS = {
    f.__name__: f
    for f in [calculate, current_time, days_until, list_notes, read_note]
}
