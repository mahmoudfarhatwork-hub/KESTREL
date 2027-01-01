"""Bounded agent runtime interface placeholder."""

class AgentRuntime:
    def create_agent(self, task_id: str, role: str, capability_set: list[str]):
        """Create an isolated agent with explicitly granted capabilities."""
        raise NotImplementedError
