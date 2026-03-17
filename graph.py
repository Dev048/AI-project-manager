from langgraph.graph import StateGraph, START, END
from state import PMState

MAX_ITERS = 10

from agents.goal_clarifier import clarify_goal
from agents.task_planner import plan_tasks
from agents.task_executor import execute_task
from agents.reflection import reflect_on_progress
from agents.final_reporter import generate_final_report
from agents.replanner import replan_tasks


def goal_clarifier_node(state: PMState):

    clarified = clarify_goal(state["goal"])

    return {
        "clarified_goal": clarified
    }

def planner_node(state: PMState):

    tasks = plan_tasks(state["clarified_goal"])

    return {
        "task_queue": tasks
    }

def select_task_node(state: PMState):

    if not state["task_queue"]:
        return {}

    task = state["task_queue"][0]

    return {
        "current_task": task
    }

def executor_node(state: PMState):

    task = state["current_task"]

    result = execute_task(task, state["clarified_goal"])

    task["result"] = result
    task["status"] = "completed"

    completed = state["completed_tasks"] + [task]

    remaining = state["task_queue"][1:]

    return {
        "completed_tasks": completed,
        "task_queue": remaining,
        "current_task": task
    }

def replanner_node(state: PMState):

    decision = replan_tasks(state)

    if decision["action"] == "keep_plan":
        return {}

    new_tasks = decision["tasks"]

    updated_queue = state["task_queue"] + [
        {
            "task_id": t["task_id"],
            "description": t["description"],
            "status": "pending",
            "result": None
        }
        for t in new_tasks
    ]

    return {
        "task_queue": updated_queue
    }


def reflection_node(state: PMState):

    reflection = reflect_on_progress(
        state["current_task"],
        state["current_task"]["result"],
        state["clarified_goal"]
    )

    return {
        "iteration": state["iteration"] + 1,
        "reflection": reflection
    }

def should_continue(state: PMState):

    if state["iteration"] >= MAX_ITERS:
        return "end"

    if not state["task_queue"]:
        return "end"

    if state["reflection"]["should_continue"] is False:
        return "end"

    return "continue"

def final_report_node(state: PMState):

    report = generate_final_report(state)

    return {
        "final_report": report
    }


def build_graph():

    graph = StateGraph(PMState)

    graph.add_node("clarify_goal", goal_clarifier_node)
    graph.add_node("plan_tasks", planner_node)
    graph.add_node("select_task", select_task_node)
    graph.add_node("execute_task", executor_node)
    graph.add_node("reflect", reflection_node)
    graph.add_node("final_report", final_report_node)
    graph.add_node("replan", replanner_node)

    graph.add_edge(START, "clarify_goal")
    graph.add_edge("clarify_goal", "plan_tasks")
    graph.add_edge("plan_tasks", "select_task")
    graph.add_edge("select_task", "execute_task")
    graph.add_edge("execute_task", "reflect")
    graph.add_edge("reflect", "replan")

    graph.add_conditional_edges(
        "replan",
        should_continue,
        {
            "continue": "select_task",
            "end": "final_report"
        }
    )
    
    graph.add_edge("final_report", END)


    return graph.compile()
