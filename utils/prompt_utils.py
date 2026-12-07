from pathlib import Path

def load_prompts(filename="prompts.txt"):
    """Load prompts from a text file.

    The file is resolved relative to the prompts/ folder in the project
    root (one level above utils/). Prompts in the file are separated by a line containing only
    "---". Surrounding whitespace is stripped and empty prompts are skipped.

    Args:
        filename: Path to the prompt file, relative to the prompts/ folder.
            Defaults to "prompts.txt".

    Returns:
        list[str]: The prompts in the order they appear in the file.

    Raises:
        FileNotFoundError: If the file does not exist.
    """
    path = Path(__file__).parent.parent / "prompts" / filename
    text = path.read_text(encoding="utf-8")
    return [p.strip() for p in text.split("\n---\n") if p.strip()]

def run_prompts(llm_model, params=None, filename="prompts.txt"):
    """Send each prompt from a file to the model and print the responses.

    Args:
        llm_model: A LangChain WatsonxLLM instance.
        params: Generation parameters. They are merged into
            llm_model.params, overriding any keys that are already set.
        filename: Path to the prompt file, relative to the prompts/ folder.
            Defaults to "prompts.txt".

    Returns:
        None. Each response is printed to the console under a numbered
        header.
    """
    if params:
        llm_model.params = {**(llm_model.params or {}), **params}

    for i, prompt in enumerate(load_prompts(filename), start=1):
        print(f"--- Prompt {i} ---")
        response = llm_model.invoke(prompt)
        print(response)