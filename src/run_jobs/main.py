from pathlib import Path
from src.new.draft import _load_jobs
jobs_yaml_path = Path("jobs.yaml")
jobs = _load_jobs(jobs_yaml_path)