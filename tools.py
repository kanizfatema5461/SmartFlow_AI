from datetime import datetime
from duckduckgo_search import DDGS

# ➕ Calculator tool
def calculator(expression: str):
    try:
        return str(eval(expression))
    except:
        return "Invalid math expression"

# 📅 Date tool
def get_date(_=None):
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# 🌐 Web search tool
def web_search(query: str):
    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=3)
            return "\n".join([str(r) for r in results])
    except:
        return "Search failed"