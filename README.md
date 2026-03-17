# AI Project Manager

A multi-agent AI system that autonomously plans, executes, evaluates, and refines tasks to achieve a given goal.

The system simulates an intelligent project manager by decomposing objectives into tasks, executing them using tools, reflecting on outcomes, and iteratively improving its plan until a final result is produced.

---

# Features

• Goal clarification and structuring
• Task planning and decomposition
• Autonomous task execution
• Tool usage (web search, data analysis)
• Reflection and evaluation loop
• Replanning based on feedback
• Final structured report generation
• Multi-agent orchestration

---

# Architecture

The system follows a **closed-loop agent workflow with tool usage**.

```mermaid
flowchart TD

A[User Goal]

A --> B[Goal Clarifier]

B --> C[Task Planner]

C --> D[Task Executor]

D --> T[Tools Layer]
T --> D

D --> E[Reflection Agent]

E --> F{Needs Replanning?}

F -->|Yes| C
F -->|No| G[Final Report]

G --> H[Output]
```

---

# Agents

Goal Clarifier
Refines and structures the user’s input goal.

Task Planner
Breaks the goal into actionable steps.

Task Executor
Executes tasks using reasoning and external tools.

Reflection Agent
Evaluates results and identifies issues or gaps.

Replanner
Adjusts the plan based on reflection feedback.

Final Reporter
Generates a structured summary of the entire process.

---

# Tools

The system integrates tools that enhance agent capabilities:

Web Search
Retrieves external information for tasks.

Data Analysis
Processes and analyzes structured data.

These tools are used by the Task Executor during execution.

---

# System Design

The system is implemented as a state-driven workflow:

• `graph.py` → orchestrates agent transitions
• `state.py` → maintains shared system state
• agents operate on and update the state
• iterative loop enables continuous improvement

This design enables:

• modular agent development
• clear data flow
• extensibility for new agents and tools

---

# Project Structure

agents/
goal_clarifier.py
task_planner.py
task_executor.py
reflection.py
replanner.py
final_reporter.py

tools/
web_search.py
data_analysis.py

utils/
json_utils.py
llm.py

graph.py
state.py
main.py

---

# Installation

```bash
git clone https://github.com/YOUR_USERNAME/ai-project-manager.git
cd ai-project-manager
pip install -r requirements.txt
```

Create environment file:

```bash
cp .env.example .env
```

Add your API keys to the `.env` file.

---

# Usage

Run the system:

```bash
python main.py
```

Provide a goal and the system will:

1. Clarify the objective
2. Plan tasks
3. Execute tasks using tools
4. Reflect on results
5. Replan if necessary
6. Generate a final report

---

# Example Goal

```text
Build a simple data analysis pipeline for CSV files
```

The system will iteratively plan, execute, and refine steps until a structured output is produced.

---

# Future Improvements

• Additional tools (code execution, APIs)
• Memory across sessions
• Parallel agent execution
• UI for workflow visualization

---

# License

This project is released under the MIT License.
