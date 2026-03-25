from crewai import Crew, Process
from tasks import all_tasks
from agents import (
    project_manager, certification_expert, safety_engineer,
    requirements_engineer, hardware_engineer, software_engineer,
    verification_engineer, compliance_agent
)

evtol_fcc_crew = Crew(
    agents=[
        project_manager,
        certification_expert,
        safety_engineer,
        requirements_engineer,
        hardware_engineer,
        software_engineer,
        verification_engineer,
        compliance_agent,
    ],
    tasks=all_tasks,
    process=Process.sequential,
    verbose=True,
    memory=False,
    cache=False,
    max_rpm=60,
)