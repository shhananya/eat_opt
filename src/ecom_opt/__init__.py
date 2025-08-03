import yaml
import os

class EcomOpt():
    def __init__(self):
        base_dir = os.path.dirname(__file__)  # src/ecom_opt/
        yaml_path = os.path.abspath(os.path.join(base_dir, "..", "..", "tasks", "seo_task.yaml"))

        with open(yaml_path, "r") as f:
            self.tasks_config = yaml.safe_load(f)
