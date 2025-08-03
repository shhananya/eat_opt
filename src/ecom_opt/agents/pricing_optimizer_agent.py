from crewai import Agent

pricing_optimizer_agent = Agent(
    role="Pricing Optimizer",
    goal="Analyze competitor pricing and suggest optimized prices",
    backstory="A pricing expert specialized in data-driven e-commerce pricing.",
    verbose=True
)
