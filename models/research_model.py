from models.model import Model


class ResearchModel(Model):
    def __init__(self):
        super().__init__()
        
    def get_research(self, research_id):
        query = f"""
        SELECT *
        FROM onderzoeken
        WHERE onderzoek_id = ?;
        """
        return self.fetch_one(query, research_id)