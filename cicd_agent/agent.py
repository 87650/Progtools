from typing import TypedDict
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END
from .prompts.pipeline_prompt import PIPELINE_PROMPT
from langchain_core.prompts import ChatPromptTemplate
from common_utils import extract_text
import os
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    project_info: str
    platform: str
    pipeline_yaml: str
    error: str

class CICDAgent:
    def __init__(self, model_name="gemini-3-flash-preview"):
        self.llm = ChatGoogleGenerativeAI(model=model_name)
        self.graph = self._build_graph()

    def _generate(self, state: AgentState):
        info = state.get("project_info", "")
        platform = state.get("platform", "github")
        
        prompt_template = ChatPromptTemplate.from_template(PIPELINE_PROMPT)
        try:
            chain = prompt_template | self.llm
            response = chain.invoke({"project_info": info, "platform": platform})
            content = extract_text(response.content)
            
            yaml_content = content.replace("```yaml", "").replace("```", "").strip()
            return {"pipeline_yaml": yaml_content}
        except Exception as e:
            return {"error": str(e)}

    def _build_graph(self):
        workflow = StateGraph(AgentState)
        workflow.add_node("generate", self._generate)
        workflow.set_entry_point("generate")
        workflow.add_edge("generate", END)
        return workflow.compile()

    def run(self, project_info: str, platform: str):
        initial_state = {"project_info": project_info, "platform": platform, "pipeline_yaml": "", "error": ""}
        return self.graph.invoke(initial_state)
