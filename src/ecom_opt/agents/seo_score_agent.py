# agents/seo_score_agent.py
from crewai import Agent
from ecom_opt.tools.seo_score_tool import SeoScoreTool

seo_score_agent = Agent(
    role="SEO Scorer",
    goal="Analyze the SEO performance of the given e-commerce site using machine learning",
    backstory="An expert in SEO and data science who uses machine learning to determine and explain SEO effectiveness.",
    verbose=True,
    allow_delegation=False,
    tools=[SeoScoreTool()]
)
