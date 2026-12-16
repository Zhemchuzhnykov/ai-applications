# Project Definition
This is a learning project for learning the usage of the LLM model with LangChain in the AI-powered application.

The nature of the tasks that this app is performing is to generate football predictions, mostly long term predictions, for example: "How many Premier League titles will Arsenal win in the next 10 years, considering the following factors: their current financial situation, infrastructure, management and ownership quality?".

## Model Inputs
Example of a prompt:
"What is the chance that Manchester United will be relegated in the next Premier League season?
Classify the chance, using the following categories:
Inevitable, highly likely, likely, possible, unlikely, highly unlikely, not possible.
The example of an appropriate answer:
It is unlikely to happen.
The quality of the squad and financial resources doesn't make it look as a realistic scenario."

## Model Outputs
Please note that the quality of outputs is defined by the AI model you use in this code. The AI model that is used in this code base might be chosen for the reasons of affordability and not produce very good answers.

## Project Objectives
1. To learn how to build AI-powered applications.
2. To use AI models in scripts.
3. To develop Python skills.
4. To develop prompting technique skills.

# Requirements

## Software Requirements
Python version 3.12
pip version 25.0.1

Please note that these versions of Python and pip are aligned with the dependancies in the requirements.txt. If you want to use newer versions, you need to update those packages as well.

ibm-watsonx-ai: v1.0.8
langchain=: v0.2.11
langchain-ibm: v0.1.7
langchain-core: v0.2.43

## Access Requirements
1. The URL to your instance of the model ibm_watsonx_ai.
2. The API key to your instance of ibm_watsonx_ai.
3. The ID of your project for calling the API of your instance of ibm_watsonx_ai.

## Cloud Configuration
In the IBM cloud cloud.ibm.com, you should:
1. Create and activate your account. Make sure no pending status is displayed here: https://cloud.ibm.com/account/settings.
2. Generate and enable an API Key: https://cloud.ibm.com/iam/apikeys.
3. Create a resource group that you will be using to add your resources to: https://cloud.ibm.com/account/resource-groups.
4. Initiate the instance of watsonx.ai Runtime that will be running your requests to the AI model: cloud.ibm.com/catalog or make sure it's already added and active: https://cloud.ibm.com/resources. Make sure watsonx.ai Runtime is created with the location that you use for this project.

On the IBM Watsonx Platform dataplatform.cloud.ibm.com:
1. Log in and activate a multi-factor authentication.
2. Make sure your envrironment doesn't filter out the resources you need with the location filter. Look at service filters at this page: https://dataplatform.cloud.ibm.com/settings/profile.
3. Create a project with the project ID you used in your code: https://dataplatform.cloud.ibm.com/projects
4. When creating a project, select the storage that you have on the storage creation page. If you don't have any, add one and continue.
5. Associate the watsonx.ai Runtime to your project as a resource: https://dataplatform.cloud.ibm.com/projects/project_ID_placeholder/manage/services

### Important! You might not see some resources on different pages where you expect to see them. 
Always keep in my mind that resources are filtered by a resource group and location. Please understand what resource group you are using and what location is assigned to your current environment. Always pay attention to the filters of the resource group and location.

# Installation

## Install
1. Create a virtual environment:
"python -m venv .venv" or "py -m venv .venv"
2. Activate a virtual environment:
- macOS/Linux: source .venv/bin/activate
- Windows (PowerShell): .venv\Scripts\Activate.ps1
- Windows (cmd): .venv\Scripts\activate.bat
3. Install dependancies:
pip install -r requirements.txt
4. Run pip install -e to create a finder program that will look for folders in the whole namespace of the project without resolving every path.

### Finder/Resolver of Path
From the step 4 of the installation, you get the finder of a path. You can see the mapping of a path and a file in the this file:
venv\Lib\site-packages\__editable___prompting_lab_0_1_0_finder.py
The mapping is in the variable "MAPPING". In order to add a new path that will be resolved across the whole project, you need to add a package to the file "pyproject.toml" to the list "packages", and run "pip install -e" again.

## Useful Action Before Start
Compare the interpreter you use (your script run by) with the one the terminal uses. They should point to the same path.

In VS Code:

Step 1. Find the Python that VS Code uses

Press Ctrl+Shift+P, type Python: Select Interpreter, and press Enter.
The list marks the current choice. Pick the one that says .venv. Its path ends in .venv\Scripts\python.exe.

Step 2. Find the Python the terminal uses

Close any open terminals, then open a new one (Terminal → New Terminal).
Check that the prompt starts with (.venv). If it doesn't, run .venv\Scripts\Activate.ps1.
Run:
python -c "import sys; print(sys.executable)"

# Project structure
The project is a collection of independent apps that share common code from `utils/`.
Each app lives in its own folder under `apps/` together with the data it uses (e.g. its prompt files).
More apps will be added over time.

```
project/
├── apps/                          # One folder per app; more apps will be added
│   ├── prompting_techniques/      # Prompting techniques: zero-shot, one-shot, few-shot, CoT, ...
│   │   ├── app.py                 # Entry point of the app
│   │   └── prompts/               # Prompt files used by this app, one technique per file
│   │       ├── basic_prompts.txt  # Prompts separated by "---"
│   │       ├── zero_shot_prompts.txt
│   │       └── ...
│   ├── LangChain_intro/           # Introduction to LangChain
│   │   └── app.py                 # Entry point of the app
│   └── .../                       # Future apps follow the same layout
├── utils/                         # Shared code, importable from any app
│   ├── __init__.py                # Marks utils/ as a package (see note below)
│   └── prompt_utils.py            # Loads prompts, asks to run them, calls the model, prints responses
├── docs/                          # Learning notes
│   └── model_params/              # Explanations of model parameters (temperature, top_k, top_p)
├── .env                           # API keys and secrets (not committed)
├── .env.example                   # Template showing which variables .env needs
├── .gitignore                     # Files Git should ignore (.env, .venv/, __pycache__/, *.egg-info/)
├── pyproject.toml                 # Makes utils/ importable from any app (pip install -e .)
├── requirements.txt               # Python dependencies
└── README.md
```

> **Note:** `__init__.py` is an empty file. It's optional since Python 3.3,
> but recommended. [Why `__init__.py` matters](https://medium.com/tricks-and-tooling-in-tech/why-init-py-matters-more-than-you-think-mastering-python-packages-for-scalable-ai-applications-ff0aef342701)

> **Note:** an app finds its own prompt files relative to its location with
> `PROMPTS_DIR = Path(__file__).parent / "prompts"`, so it works from any working directory.

# Conventions in This Project
This project has conventions on which the code depends.
1. The three dash sigh "---" separates promts if more than one prompt is in a txt file.

# Developer Interactions
The main script has the control logic to ask a developer if he/she wants to initiate the model response for a certain prompt through the input mechanism. The developer is asked in the terminal to confirm the run of certain prompt execution. The developer has to provide one of the following inputs:
- "y" or "yes" for launching the model
- "n" or "not" for skipping the model call

In this way, it is not necessary to constantly comment in and comment out the model calls when a developer is working on a particular prompting technique to avoid slow execution or flooding the terminal with outputs, not to mention the costs of excessive model compute.