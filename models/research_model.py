from models.model import Model


class ResearchModel(Model):
        
    def get_research(self, research_id):
        query = """
        SELECT *
        FROM onderzoeken
        WHERE onderzoek_id = ?;
        """
        try:
            result = self.fetch_one(query, research_id)
            if result:
                return {
                    "data": result,
                    "message": "Research found"
                    }, 200
            else:
                return {
                    "data": None,
                    "message": "Research not found"
                    }, 404
        except Exception:
            return {
                "data": None,
                "message": "An internal server error occurred"
                }, 500