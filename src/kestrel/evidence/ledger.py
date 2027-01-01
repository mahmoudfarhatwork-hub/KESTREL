"""Append-only evidence ledger interface placeholder."""

class EvidenceLedger:
    def append_event(self, event: dict) -> str:
        """Append and return an immutable event identifier."""
        raise NotImplementedError
