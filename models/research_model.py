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
            SELECT oz.*
            FROM onderzoeken AS oz
            INNER JOIN organisaties AS org ON org.organisatie_id = oz.organisatie_id
            WHERE oz.onderzoek_id = ?
            AND org.email = ?;
            """
            return self.fetch_one(query, research_id, user_email)
                    
        if role == "ervaringsdeskundige":
            query = """
            SELECT oz.*
            FROM onderzoeken AS oz
            INNER JOIN beperkingen AS bp ON bp.beperking_naam = oz.beperking
            INNER JOIN gebruiker_beperking AS gbp ON gbp.beperking_id = bp.beperking_id
            INNER JOIN gebruikers AS g ON g.gebruiker_id = gbp.gebruiker_id
            WHERE g.email = ?
            AND oz.status = 'Goedgekeurd'
            AND oz.beschikbaar = 1
            AND (JULIANDAY('now') - JULIANDAY(g.geboortedatum)) / 365.25 BETWEEN oz.leeftijd_doelgroep_van AND oz.leeftijd_doelgroep_tot
            AND bp.beperking_naam = oz.beperking
            AND oz.onderzoek_id = ?
            """
            return self.fetch_one(query, user_email, research_id)

    def get_all_research(self, **kwargs):
        user_email = kwargs.get("user_email")
        role = kwargs.get("role")
        search_term = kwargs.get("search_term")
        sort_by = kwargs.get("sort_by")
        order = kwargs.get("order")
        
        if role == "admin":
            query = """
            SELECT oz.*
            FROM onderzoeken oz
            """
            if sort_by:
                query += f"ORDER BY {sort_by} {order}"
            if search_term:
                query += """
                WHERE (
                    LOWER(oz.onderzoek_id) LIKE LOWER(?)
                    OR LOWER(oz.titel) LIKE LOWER(?)
                    OR LOWER(oz.status) LIKE LOWER(?)
                    OR LOWER(oz.begindatum) LIKE LOWER(?)
                    OR LOWER(oz.einddatum) LIKE LOWER(?)
                    OR LOWER(oz.onderzoek_type) LIKE LOWER(?)
                    OR LOWER(oz.locatie) LIKE LOWER(?)
                    OR LOWER(oz.beloning) LIKE LOWER(?)
                    OR LOWER(oz.leeftijd_doelgroep_van) LIKE LOWER(?)
                    OR LOWER(oz.leeftijd_doelgroep_tot) LIKE LOWER(?)
                    OR LOWER(oz.beperking) LIKE LOWER(?)
                )
                """
                args = [f"%{search_term}%"] * 11
                return self.fetch_all(query, *args)
            return self.fetch_all(query)
        
        if role == "organisatie":
            query = """
            SELECT oz.*
            FROM onderzoeken AS oz
            INNER JOIN organisaties AS org ON org.organisatie_id = oz.organisatie_id
            WHERE org.email = ?
            """
            if sort_by:
                query += f"ORDER BY {sort_by} {order}"
            args = [user_email]
            if search_term:
                query += """
                AND (
                    LOWER(oz.onderzoek_id) LIKE LOWER(?)
                    OR LOWER(oz.titel) LIKE LOWER(?)
                    OR LOWER(oz.status) LIKE LOWER(?)
                    OR LOWER(oz.begindatum) LIKE LOWER(?)
                    OR LOWER(oz.einddatum) LIKE LOWER(?)
                    OR LOWER(oz.onderzoek_type) LIKE LOWER(?)
                    OR LOWER(oz.locatie) LIKE LOWER(?)
                    OR LOWER(oz.beloning) LIKE LOWER(?)
                    OR LOWER(oz.leeftijd_doelgroep_van) LIKE LOWER(?)
                    OR LOWER(oz.leeftijd_doelgroep_tot) LIKE LOWER(?)
                    OR LOWER(oz.beperking) LIKE LOWER(?)
                )
                """
                args.extend([f"%{search_term}%"] * 11)
                return self.fetch_all(query, *args)
            return self.fetch_all(query, user_email)
        
        if role == "ervaringsdeskundige":
            query = """
            SELECT oz.*
            FROM onderzoeken AS oz
            INNER JOIN beperkingen AS bp ON bp.beperking_naam = oz.beperking
            INNER JOIN gebruiker_beperking AS gbp ON gbp.beperking_id = bp.beperking_id
            INNER JOIN gebruikers AS g ON g.gebruiker_id = gbp.gebruiker_id
            WHERE g.email = ?
            AND oz.status = 'Goedgekeurd'
            AND oz.beschikbaar = 1
            AND (JULIANDAY('now') - JULIANDAY(g.geboortedatum)) / 365.25 BETWEEN oz.leeftijd_doelgroep_van AND oz.leeftijd_doelgroep_tot
            AND bp.beperking_naam = oz.beperking 
            """
            if sort_by:
                query += f"ORDER BY {sort_by} {order}"
            args = [user_email]
            if search_term:
                query += """
                AND (
                    LOWER(oz.titel) LIKE LOWER(?)
                    OR LOWER(oz.begindatum) LIKE LOWER(?)
                    OR LOWER(oz.einddatum) LIKE LOWER(?)
                    OR LOWER(oz.onderzoek_type) LIKE LOWER(?)
                    OR LOWER(oz.locatie) LIKE LOWER(?)
                    OR LOWER(oz.beloning) LIKE LOWER(?)
                    OR LOWER(oz.beperking) LIKE LOWER(?)
                )
                """
                args.extend([f"%{search_term}%"] * 7)
                return self.fetch_all(query, *args)
            return self.fetch_all(query, user_email)
        
    def add_research(self, **kwargs):
        pass
    
    def update_research(self, **kwargs):
        pass
    
    def delete_research(self, **kwargs):
        pass