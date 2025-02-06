from models.model import Model


class ResearchModel(Model):
        
    def get_research(self, **kwargs):
        research_id = kwargs.get("research_id")
        user_email = kwargs.get("user_email")
        role = kwargs.get("role")
        
        if role == "admin":
            query = """
            SELECT *
            FROM onderzoeken
            WHERE onderzoek_id = ?;
            """
            return self.fetch_one(query, research_id)
        
        if role == "organisatie":
            query = """
            SELECT *
            FROM onderzoeken
            INNER JOIN organisaties ON organisaties.organisatie_id = onderzoeken.organisatie_id 
            WHERE onderzoeken.onderzoek_id = ?
            AND organisaties.email = ?;
            """
            return self.fetch_one(query, research_id, user_email)
        
        if role == "ervaringsdeskundige":
            query = """
            SELECT *
            FROM onderzoeken
            WHERE onderzoek_id = ?
            AND status = Goedgekeurd;
            """
            return self.fetch_one(query, research_id)

    def get_all_research(self, **kwargs):
        user_email = kwargs.get("user_email")
        role = kwargs.get("role")
        research_type = kwargs.get("research_type")
        
        if role == "admin":
            query = """
            SELECT *
            FROM onderzoeken
            """
            if research_type:
                query += " WHERE onderzoek_type = ?"
            return self.fetch_all(query, research_type if research_type else None)
        
        if role == "organisatie":
            query = """
            SELECT *
            FROM onderzoeken
            INNER JOIN organisaties ON organisaties.organisatie_id = onderzoeken.organisatie_id 
            WHERE organisaties.email = ?
            """
            if research_type:
                query += " AND onderzoeken.onderzoek_type = ?"
                return self.fetch_all(query, user_email, research_type)
            return self.fetch_all(query, user_email)
        
        if role == "ervaringsdeskundige":
            query = """
            SELECT *
            FROM onderzoeken
            WHERE status = Goedgekeurd
            """
            if research_type:
                query += " AND onderzoek_type = ?"
                return self.fetch_all(query, user_email, research_type)
            return self.fetch_all(query, user_email)