import os
import yaml
from dotenv import load_dotenv
from typing import List
from crewai import Crew, Process, Task

# Agent imports
from ecom_opt.agents.seo_agent import seo_agent
from ecom_opt.agents.seo_score_agent import seo_score_agent
from ecom_opt.agents.researcher_agent import researcher_agent
from ecom_opt.agents.product_auditor_agent import product_auditor_agent
from ecom_opt.agents.pricing_optimizer_agent import pricing_optimizer_agent

load_dotenv()

class EcomOpt:

    

    def __init__(self):
        config_path = os.path.abspath("tasks/seo_task.yaml")
        with open(config_path, "r") as f:
            raw_config = yaml.safe_load(f)

        self.tasks_config = {
            task["id"]: task for task in raw_config.get("tasks", [])
        }

    def create_tasks(self) -> List[Task]:
     tasks = []
     for key, agent in [
        ("research_task", researcher_agent),
        ("seo_score_task", seo_score_agent),
        ("seo_analysis_task", seo_agent),
        ("product_audit_task", product_auditor_agent),
        ("pricing_optimization_task", pricing_optimizer_agent),
    ]:
        task_config = self.tasks_config[key].copy()
        task_config.pop("id", None)  
        task = Task(agent=agent, **task_config)
        tasks.append(task)
     return tasks


    def crew(self) -> Crew:
        return Crew(
            agents=[
                researcher_agent,
                seo_score_agent,
                seo_agent,
                product_auditor_agent,
                pricing_optimizer_agent,
            ],
            tasks=self.create_tasks(),
            process=Process.sequential,
            verbose=True
        )
    def run(self, product_url: str):
        crew = self.crew()
        return crew.kickoff(inputs={"product_url": product_url})