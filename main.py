from graph import build_graph

def run():

    app = build_graph()

    state = {
        "goal": "Build an AI system that evaluates startup ideas.",
        "clarified_goal": None,
        "task_queue": [],
        "completed_tasks": [],
        "current_task": None,
        "iteration": 0,
        "reflection": None,
        "final_report": None
    }

    result = app.invoke(state)

    print("\nFINAL STATE\n")
    print(result)


if __name__ == "__main__":
    run()
