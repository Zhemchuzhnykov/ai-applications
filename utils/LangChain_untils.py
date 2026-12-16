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
        variable: input(f"Enter a value for '{variable}' fot the template '{prompt_template.template}': ").strip()
        for variable in prompt_template.input_variables
    }

    return chain.invoke(template_values)