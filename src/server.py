"""
FastMCP Server – MyDevAssistant
A simple MCP server exposing developer tools to AI models.
"""

from pathlib import Path

from fastmcp import FastMCP

# ── Server setup ──────────────────────────────────────────────────────────────

NOTES_DIR = Path(__file__).parent.parent / "example_notes"
NOTES_DIR.mkdir(exist_ok=True)

mcp = FastMCP("MyDevAssistant")

# ── Math tools ────────────────────────────────────────────────────────────────


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b


# ── File tools ────────────────────────────────────────────────────────────────


@mcp.tool()
def list_files() -> list[str]:
    """List all files in the current workspace directory."""
    workspace = Path(__file__).parent.parent
    return [
        str(p.relative_to(workspace))
        for p in workspace.rglob("*")
        if p.is_file() and ".git" not in p.parts
    ]


@mcp.tool()
def read_file(filename: str) -> str:
    """
    Read the contents of a text file in the workspace.

    Args:
        filename: Relative path to the file (e.g. 'src/server.py')

    Returns:
        The file contents as a string.

    Raises:
        ValueError: If the file does not exist or is outside the workspace.
    """
    workspace = Path(__file__).parent.parent
    target = (workspace / filename).resolve()

    # Security: prevent path traversal outside workspace
    if not target.is_relative_to(workspace.resolve()):
        raise ValueError("Access denied: file is outside the workspace.")

    if not target.exists():
        raise ValueError(f"File not found: {filename}")

    if not target.is_file():
        raise ValueError(f"Not a file: {filename}")

    return target.read_text(encoding="utf-8")


# ── Note tools ────────────────────────────────────────────────────────────────


@mcp.tool()
def create_note(title: str, content: str) -> str:
    """
    Create a markdown note in the example_notes folder.

    Args:
        title:   Title of the note (used as filename).
        content: Body text of the note (plain text or markdown).

    Returns:
        Confirmation message with the path to the created note.
    """
    # Sanitize title to a safe filename
    safe_title = "".join(c if c.isalnum() or c in " _-" else "_" for c in title)
    safe_title = safe_title.strip().replace(" ", "_")

    if not safe_title:
        raise ValueError("Title must contain at least one alphanumeric character.")

    note_path = NOTES_DIR / f"{safe_title}.md"
    note_path.write_text(f"# {title}\n\n{content}\n", encoding="utf-8")

    return f"Note created: example_notes/{safe_title}.md"


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    mcp.run()  # ✅ defaults to stdio