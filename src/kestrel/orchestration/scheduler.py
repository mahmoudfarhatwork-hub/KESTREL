"""Adaptive scheduler interface placeholder."""

class AdaptiveScheduler:
    def plan(self, task_graph: dict, resource_budget: dict) -> dict:
        """Produce a bounded schedule; must never grant capabilities."""
        raise NotImplementedError
