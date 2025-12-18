class ReportSchema:
    """
    Standard format for utilization & analytics reports.
    """

    @staticmethod
    def utilization(report):
        return {
            "resource": report["resource"],
            "type": report["type"],
            "total_hours": report["total_hours"],
            "upcoming_bookings": report["upcoming_bookings"]
        }
