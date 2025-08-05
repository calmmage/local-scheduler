import asyncio
from pathlib import Path
from typing import List
from models import Job, JobRun
from tqdm.auto import tqdm

async def _run_job(job: Job) -> JobRun:

    env_vars = None
    pass

def _run_job_sync(job: Job) -> JobRun:
    pass

async def _run_jobs(jobs: List[Job]) -> List[JobRun]:
    pass

def _run_jobs_sync(jobs: List[Job], disable_tqdm: bool = False) -> List[JobRun]:
    job_runs = []
    for job in tqdm(jobs, disable=disable_tqdm):
        job_run = _run_job_sync(job)
        job_runs.append(job_run)
    return job_runs

def _load_jobs(path: Path) -> List[Job]:
    import yaml
    with open(path) as f:
        data = yaml.load(f, Loader=yaml.FullLoader)
    jobs = [Job(**item) for item in data]
    return jobs


async def _log_job(job_run: JobRun) -> None:
    pass

async def _log_jobs(job_runs: List[JobRun]) -> None:
    pass