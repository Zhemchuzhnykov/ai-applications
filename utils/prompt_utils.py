from pathlib import Path

def load_prompts(filename="prompts.txt"):
    """Load prompts from a text file.

    Prompts in the file are separated by a line containing only "---".
    Surrounding whitespace is stripped and empty prompts are skipped.

    Args:
        filename: Path to the prompt file (str or pathlib.Path), for example
            PROMPTS_DIR / "basic_prompts.txt". A relative path is resolved
            against the current working directory. Defaults to "prompts.txt".

    Returns:
        list[str]: The prompts in the order they appear in the file.

    Raises:
        FileNotFoundError: If the file does not exist.
    """
    text = Path(filename).read_text(encoding="utf-8")
    return [p.strip() for p in text.split("\n---\n") if p.strip()]

def ask_to_run(filename):
    """Ask the developer in the terminal whether to run the prompts from a file.

    The question is repeated until the answer is "y"/"yes" or "n"/"no"
    (case-insensitive).

    Args:
        filename: The prompt file the question is about, as passed to
            run_prompts.

    Returns:
        bool: True if the developer wants to run the prompts now, False otherwise.
    """
    question = (
        f"Do you want to generate the model response for the prompts "
        f"in the file '{filename}'? [y/n]: "
    )
    while True:
        answer = input(question).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            print(f"Skipping '{filename}'.\n")
            return False
        print("Please answer 'y' or 'n'.")

def run_prompts(llm_model, params=None, filename="prompts.txt"):
    """Send each prompt from a file to the model and print the responses.

    Args:
        llm_model: A LangChain WatsonxLLM instance.
        params: Generation parameters. They are merged into
            llm_model.params, overriding any keys that are already set.
        filename: Path to the prompt file (str or pathlib.Path), passed on
            to load_prompts. Defaults to "prompts.txt".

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