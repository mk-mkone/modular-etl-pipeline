from graphviz import Digraph
from etl_core.base.base_task import BaseTask
from typing import Dict, List


def visualize_dag(
    tasks: List[BaseTask],
    dependencies: Dict[str, List[str]],
    output_path: str = "dag.png",
):
    dot = Digraph(comment="ETL Pipeline DAG", format="png")
    task_names = [task.__class__.__name__ for task in tasks]

    # Add nodes
    for name in task_names:
        dot.node(name)

    # Add edges
    for task, deps in dependencies.items():
        for dep in deps:
            dot.edge(dep, task)

    dot.render(output_path, view=False)
    print(f"DAG rendered to {output_path}")
