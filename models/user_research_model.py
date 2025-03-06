from models.model import Model

class UserResearchModel(Model):

    def create_user_research(self, research_id, user_id):
        if self.user_research_exists(research_id, user_id):
            return "already_joined"

        query = """
        INSERT INTO gebruiker_onderzoek (onderzoek_id, gebruiker_id, status)
        VALUES (?, ?, 'Nieuw')
        """
        return self.insert_one(query, research_id, user_id)
    
    def delete_user_research(self, research_id, user_id):
        query = """
        DELETE FROM gebruiker_onderzoek
        WHERE onderzoek_id = ? AND gebruiker_id = ? 
        """
        return self.delete(query, research_id, user_id)

    def user_research_exists(self, research_id, user_id):
        query = """
        SELECT 1
        FROM gebruiker_onderzoek
        WHERE onderzoek_id = ? AND gebruiker_id = ?
        LIMIT 1
        """
        return self.fetch_one(query, research_id, user_id)
    
    def get_user_researches(self, **kwargs):
        pass
