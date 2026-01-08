from typing import TypedDict, Annotated, List
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END
from .prompts.review_prompt import REVIEW_PROMPT
from langchain_core.prompts import ChatPromptTemplate
from common_utils import extract_text
import os
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    content: str
    report: str
    error: str

class CodeReviewAgent:
    def __init__(self, model_name="gemini-3-flash-preview"):
        self.llm = ChatGoogleGenerativeAI(model=model_name)
        self.graph = self._build_graph()

    def _analyze_code(self, state: AgentState):
        content = state.get("content", "")
        if not content:
            return {"error": "No content to analyze"}
        
        # Security: Using ChatPromptTemplate to avoid .format() issues with curly braces in code
        prompt_template = ChatPromptTemplate.from_template(REVIEW_PROMPT)
        try:
            # LangChain handles the variable injection safely
            chain = prompt_template | self.llm
            response = chain.invoke({"code": content})
            report = extract_text(response.content)
            return {"report": report}
        except Exception as e:
            return {"error": str(e)}

    def _build_graph(self):
        workflow = StateGraph(AgentState)
        
        workflow.add_node("analyze", self._analyze_code)
        
        workflow.set_entry_point("analyze")
        workflow.add_edge("analyze", END)
        
        return workflow.compile()

    def run(self, content: str):
        initial_state = {"content": content, "report": "", "error": ""}
        return self.graph.invoke(initial_state)
