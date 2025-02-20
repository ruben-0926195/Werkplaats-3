from models.model import Model

class UserResearchModel(Model):

    def create_user_research(self, **kwargs):
        research_id = kwargs.get("research_id")
        user_email = kwargs.get("user_email")
        role = kwargs.get("role")

        if role == "ervaringsdeskundige":
            query = """
            INSERT INTO gebruiker_onderzoek (onderzoek_id, gebruiker_id, status)
            VALUES (?, (SELECT gebruiker_id FROM gebruikers WHERE email = ?), 'Nieuw')
            """
            return self.insert_one(query, research_id, user_email)
        return None
    
    # ERROL https://dev.azure.com/RACSoftwareDevelopment/Werkplaatsen_jaar1/_boards/board/t/1E2/Backlog%20items/?workitem=2646
    def get_user_researches(self, **kwargs):
        return None
