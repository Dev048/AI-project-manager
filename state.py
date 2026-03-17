from typing import TypedDict, List, Dict, Optional


class Task(TypedDict):
    task_id: int
    description: str
    status: str
    result: Optional[str]


class PMState(TypedDict):
    goal: str
    clarified_goal: Optional[str]
    task_queue: List[Task]
    completed_tasks: List[Task]
    current_task: Optional[Task]
    iteration: int
    reflection: Optional[dict] 
    final_report: Optional[str]
