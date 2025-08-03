from crewai import Agent
from ecom_opt.tools.seo_score_tool import SeoScoreTool
from ecom_opt.tools.seo_feature_extractor import extract_seo_features, calculate_seo_score


from crewai import Agent

seo_agent = Agent(
    role="SEO Optimization Specialist",
    goal="Audit the SEO content and metadata of an e-commerce site and suggest improvements.",
    backstory="An experienced SEO consultant helping online stores increase visibility.",
    verbose=True,
    allow_delegation=False,
)

