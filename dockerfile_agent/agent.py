from typing import TypedDict
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END
from .prompts.dockerfile_prompt import DOCKERFILE_PROMPT
from langchain_core.prompts import ChatPromptTemplate
from common_utils import extract_text
import os
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    project_info: str
    dockerfile: str
    dockerignore: str
    error: str

class DockerfileAgent:
    def __init__(self, model_name="gemini-3-flash-preview"):
        self.llm = ChatGoogleGenerativeAI(model=model_name)
        self.graph = self._build_graph()

    def _generate(self, state: AgentState):
        info = state.get("project_info", "")
        if not info:
            return {"error": "No project info provided"}
            
        prompt_template = ChatPromptTemplate.from_template(DOCKERFILE_PROMPT)
        try:
            chain = prompt_template | self.llm
            response = chain.invoke({"project_info": info})
            content = extract_text(response.content)
            
            # Parsing the output
            dockerfile = ""
            dockerignore = ""
            
            if "---DOCKERFILE---" in content and "---DOCKERIGNORE---" in content:
                parts = content.split("---DOCKERFILE---")[1].split("---DOCKERIGNORE---")
                dockerfile = parts[0].strip()
                dockerignore = parts[1].strip()
            else:
                dockerfile = content # Fallback
                
            return {"dockerfile": dockerfile, "dockerignore": dockerignore}
        except Exception as e:
            return {"error": str(e)}

    def _build_graph(self):
        workflow = StateGraph(AgentState)
        workflow.add_node("generate", self._generate)
        workflow.set_entry_point("generate")
        workflow.add_edge("generate", END)
        return workflow.compile()

    def run(self, project_info: str):
        initial_state = {"project_info": project_info, "dockerfile": "", "dockerignore": "", "error": ""}
        return self.graph.invoke(initial_state)
