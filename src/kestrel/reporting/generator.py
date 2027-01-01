"""Evidence-backed report generation interface placeholder."""

class ReportGenerator:
    def build_full_log(self, assessment_id: str):
        raise NotImplementedError

    def build_finding_report(self, finding_id: str):
        raise NotImplementedError

    def build_hackerone_draft(self, finding_id: str):
        """Generate a draft only; never submit externally."""
        raise NotImplementedError
