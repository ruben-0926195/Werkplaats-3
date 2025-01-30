from models.model import Model


class ResearchModel(Model):
        
    def get_research(self, research_id):
        query = """
        SELECT *
        FROM onderzoeken
        WHERE onderzoek_id = ?;
        """
        return self.fetch_one(query, research_id)