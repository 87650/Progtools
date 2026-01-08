from typing import TypedDict, List
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END
from .prompts.troubleshoot_prompt import TROUBLESHOOT_PROMPT
from .tools.knowledge_base import get_kb_info
from langchain_core.prompts import ChatPromptTemplate
from common_utils import extract_text
import os
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    input_data: str
    kb_context: str
    diagnosis: str
    error: str

class TroubleshootAgent:
    def __init__(self, model_name="gemini-3-flash-preview"):
        self.llm = ChatGoogleGenerativeAI(model=model_name)
        self.graph = self._build_graph()

    def _get_context(self, state: AgentState):
        input_data = state.get("input_data", "")
        # Keywords for KB lookup
        keywords = ["502", "OOM", "Crash", "Connection", "Internal Server", "Timeout", "DiskFull", "Permission"]
        context = []
        for kw in keywords:
            if kw.lower() in input_data.lower():
                info = get_kb_info(kw)
                if info != "No specific KB entry found for this keyword.":
                    context.append(info)
        
        return {"kb_context": "\n".join(context) if context else "No relevant KB entries found."}

    def _analyze(self, state: AgentState):
        prompt_template = ChatPromptTemplate.from_template(TROUBLESHOOT_PROMPT)
        try:
            chain = prompt_template | self.llm
            response = chain.invoke({
                "input_data": state["input_data"],
                "kb_context": state["kb_context"]
            })
            content = extract_text(response.content)
            return {"diagnosis": content}
        except Exception as e:
            return {"error": str(e)}

    def _build_graph(self):
        workflow = StateGraph(AgentState)
        workflow.add_node("get_context", self._get_context)
        workflow.add_node("analyze", self._analyze)
        
        workflow.set_entry_point("get_context")
        workflow.add_edge("get_context", "analyze")
        workflow.add_edge("analyze", END)
        
        return workflow.compile()

    def run(self, input_data: str):
        initial_state = {"input_data": input_data, "kb_context": "", "diagnosis": "", "error": ""}
        return self.graph.invoke(initial_state)
