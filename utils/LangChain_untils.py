from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from pathlib import Path

def get_prompt_templates(prompt_path):
    """Generates the instance of the class PromptTemplate with the consumed templates

    Args:
        prompt_path: Path to the prompt template file (str or pathlib.Path)

    Returns:
        The instance of the class PromptTemplate with the consumed templates
    """
    template = Path(prompt_path).read_text(encoding="utf-8")
    
    return PromptTemplate.from_template(template)

# The project root (the parent of utils/); relative .txt paths are resolved against it
PROJECT_ROOT = Path(__file__).resolve().parent.parent

def ask_template_value(variable, template):
    """Ask the developer in the terminal for the value of one template variable.

    The developer can either type the value itself, or the path to a .txt file
    whose content becomes the value. A path ending in ".txt" is resolved
    relative to the project root, e.g. "apps/LangChain_intro/inputs/content.txt".
    If that file does not exist, the question is asked again.

    Args:
        variable: The name of the template variable, e.g. "content".
        template: The template text, shown to the developer for context.

    Returns:
        str: The value typed in the terminal or the content of the .txt file.
    """
    question = (
        f"Enter a value for '{variable}' for the template '{template}'\n"
        f"(or a path to a .txt file relative to the project root): "
    )
    while True:
        answer = input(question).strip()
        if not answer.lower().endswith(".txt"):
            return answer

        file_path = PROJECT_ROOT / answer
        if file_path.is_file():
            return file_path.read_text(encoding="utf-8").strip()
        print(f"File not found: {file_path}. Please try again.")

def invoke_template_pipeline(prompt_path, llm):
    """Generates the instance of the class RunnableSequence - pipeline for the content generation
    Ask the developer in the terminal for a value of each template variable,
    e.g. {adjective} and {content} in basic_template.txt
    Invokes the chain with the passed template and chosen values for placeholders

    Args:
        prompt_path: The path to the prompt to use as an input to the generated chain
        llm: the instance of the used LLM model

    Returns:
        The model response after running the pipeline
    """
    prompt_template = get_prompt_templates(prompt_path)

    def format_prompt(variables):
        return prompt_template.format(**variables)

    chain = (
            RunnableLambda(format_prompt)
            | llm 
            | StrOutputParser()
        )

    template_values = {
        variable: ask_template_value(variable, prompt_template.template)
        for variable in prompt_template.input_variables
    }

    return chain.invoke(template_values)