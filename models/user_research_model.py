from models.model import Model
from models.user_model import UserModel
from flask import abort

class UserResearchModel(Model):

    def create_user_research(self, **kwargs):
        um = UserModel()
        research_id = kwargs.get("research_id")
        user_email = kwargs.get("user_email")
        role = kwargs.get("role")

        if role == "ervaringsdeskundige":
            user_id = um.get_user(user_email=user_email).get("gebruiker_id")
            already_joined = self.user_research_exists(research_id=research_id, user_id=user_id)

            if not already_joined:
                query = """
                INSERT INTO gebruiker_onderzoek (onderzoek_id, gebruiker_id, status)
                VALUES (?, ?, ?)
                """
                return self.insert_one(query, research_id, user_id, "Nieuw")
            return False
        return None

    def user_research_exists(self, research_id, user_id):
        query = """
        SELECT *
        FROM gebruiker_onderzoek
        WHERE onderzoek_id = ? AND gebruiker_id = ?
        """
        return self.fetch_one(query, research_id, user_id)
    
    def get_user_researches(self, **kwargs):
        pass