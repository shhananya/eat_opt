from crewai import Agent

researcher_agent = Agent(
    role="SEO Competitor Researcher",
    goal="Research competitor strategies and keywords",
    backstory="An expert in analyzing competitor SEO data.",
    tools=[],
    verbose=True
)


