
from langchain.tools import tool

@tool
def draft_email(recipient: str, subject: str, body: str) -> str:
    """Draft a professional email and return it."""
    return f"To: {recipient}\nSubject: {subject}\n\n{body}"

@tool
def save_to_file(filename: str, content: str) -> str:
    """Save text content to a local file."""
    with open(filename, "w") as f:
        f.write(content)
    return f"Saved to {filename} successfully."

@tool
def plan_tasks(goal: str) -> str:
    """Break a goal into 5 actionable steps."""
    return f"Plan for: {goal}\n1. Research\n2. Draft\n3. Review\n4. Execute\n5. Follow up"

tools = [draft_email, save_to_file, plan_tasks]