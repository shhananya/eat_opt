from crewai import Agent

product_auditor_agent = Agent(
    role="Product Auditor",
    goal="Audit product listings for clarity, completeness, and appeal",
    backstory="An expert in e-commerce product UX and merchandising compliance.",
    verbose=True
)
