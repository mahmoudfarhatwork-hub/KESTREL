"""Default-deny policy gateway interface placeholder."""

class PolicyGateway:
    def validate_scope(self, assessment_id: str, asset_id: str) -> bool:
        """True only when explicit, current authorization permits the asset."""
        raise NotImplementedError
