from app.services.conflict_engine import ConflictEngine
from app.utils.exceptions import ConflictException

class RecommendationEngine:
    """
    Suggests best-fit resources for an event.
    """

    @staticmethod
    def recommend(resources, event):
        suggestions = []

        for resource in resources:
            try:
                ConflictEngine.check_resource_conflict(
                    resource.id,
                    event.start_time,
                    event.end_time,
                    exclude_event_id=event.id
                )
            except ConflictException:
                continue

            score = 0

            if resource.is_active:
                score += 20

            score += min(resource.capacity * 5, 25)
            score -= len(resource.allocations) * 2

            suggestions.append({
                "resource": resource,
                "score": score
            })

        return sorted(suggestions, key=lambda x: x["score"], reverse=True)
