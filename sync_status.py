"""Minimal workspace sync marker for Antigravity & Gemini."""


def get_workspace_info() -> dict:
    """Return basic metadata for the shared sync repository."""
    return {
        "repo": "jiapengkong27-cmyk/ai-workspace-sync",
        "progress_file": "PROGRESS.md",
    }


if __name__ == "__main__":
    print(get_workspace_info())
