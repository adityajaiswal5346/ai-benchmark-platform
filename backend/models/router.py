"""
backend/models/router.py
Maps frontend model selection strings to actual Ollama model names.
"""

# ── Model mapping ────────────────────────────────────────────────────────────
MODELS = {
    "small":  "phi",        # Phi-3 via Ollama
    "medium": "mistral",    # Mistral 7B via Ollama
    # Add more here as you pull additional models:
    # "large": "llama3",
}

DEFAULT_MODEL = "phi"


def get_model_name(user_choice: str) -> str:
    """
    Resolve a frontend model key to an Ollama model name.

    Args:
        user_choice: One of "small", "medium", etc.

    Returns:
        The Ollama model name string (e.g. "phi", "mistral").
    """
    return MODELS.get(user_choice, DEFAULT_MODEL)


def list_models() -> dict:
    """Return the full model mapping (useful for /models endpoint)."""
    return MODELS
