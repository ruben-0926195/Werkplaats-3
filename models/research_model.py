from models.model import Model


class ResearchModel(Model):
        
    def get_all_research(self, **kwargs):
        id = kwargs.get("id")
        role = kwargs.get("role")
        search_term = kwargs.get("search_term")
        sort_by = kwargs.get("sort_by")
        order = kwargs.get("order")
        hide_joined = kwargs.get("hide_joined")
        args = None
        
        if role == "admin":
            query = """
           SELECT 
                   oz.*,
                   g.gebruiker_id, 
                   g.voornaam || ' ' || COALESCE(g.tussenvoegsel || '', '') || ' ' || g.achternaam AS gebruiker_naam
               FROM onderzoeken oz
               LEFT JOIN gebruiker_onderzoek go ON oz.onderzoek_id = go.onderzoek_id
               LEFT JOIN gebruikers g ON go.gebruiker_id = g.gebruiker_id
            """
            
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
                
            if sort_by:
                query += f"ORDER BY oz.{sort_by} {order}"
                
            if args:
                return self.fetch_all(query, *args)
            
            return self.fetch_all(query)
        
        if role == "organisatie":
            query = """
            SELECT oz.*
            FROM onderzoeken AS oz
            INNER JOIN organisaties AS org ON org.organisatie_id = oz.organisatie_id
            WHERE org.organisatie_id = ?
            """

            args = [id]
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
                
            if sort_by:
                query += f"ORDER BY {sort_by} {order}"
                
            return self.fetch_all(query, *args)

        if role == "ervaringsdeskundige":
            query = """
            SELECT oz.*
            FROM onderzoeken AS oz
            INNER JOIN beperkingen AS bp ON bp.beperking_naam = oz.beperking
            INNER JOIN gebruiker_beperking AS gbp ON gbp.beperking_id = bp.beperking_id
            INNER JOIN gebruikers AS g ON g.gebruiker_id = gbp.gebruiker_id
            LEFT JOIN gebruiker_onderzoek AS go ON go.onderzoek_id = oz.onderzoek_id AND go.gebruiker_id = ?
            WHERE g.gebruiker_id = ?
            AND oz.status = 'Goedgekeurd'
            AND oz.beschikbaar = 1
            AND (JULIANDAY('now') - JULIANDAY(g.geboortedatum)) / 365.25 BETWEEN oz.leeftijd_doelgroep_van AND oz.leeftijd_doelgroep_tot
            AND bp.beperking_naam = oz.beperking
            """

            args = [id, id]

            if hide_joined:
                query += " AND go.onderzoek_id IS NULL"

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

            if sort_by:
                query += f" ORDER BY {sort_by} {order}"

            return self.fetch_all(query, *args)

    def get_research(self, research_id, id, role):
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
            AND org.organisatie_id = ?;
            """
            return self.fetch_one(query, research_id, id)
                    
        if role == "ervaringsdeskundige":
            query = """
            SELECT oz.*
            FROM onderzoeken AS oz
            INNER JOIN beperkingen AS bp ON bp.beperking_naam = oz.beperking
            INNER JOIN gebruiker_beperking AS gbp ON gbp.beperking_id = bp.beperking_id
            INNER JOIN gebruikers AS g ON g.gebruiker_id = gbp.gebruiker_id
            WHERE g.gebruiker_id = ?
            AND oz.status = 'Goedgekeurd'
            AND oz.beschikbaar = 1
            AND (JULIANDAY('now') - JULIANDAY(g.geboortedatum)) / 365.25 BETWEEN oz.leeftijd_doelgroep_van AND oz.leeftijd_doelgroep_tot
            AND bp.beperking_naam = oz.beperking
            AND oz.onderzoek_id = ?
            """
            return self.fetch_one(query, id, research_id)
        
    def create_research(self, **kwargs):
        data = kwargs.get('data', {})
        id = kwargs.get('id')

        title = data.get('title')
        available = data.get('available', 0)
        description = data.get('description')
        start_date = data.get('start_date')
        end_date = data.get('end_date')
        research_type = data.get('research_type')
        location = data.get('location')
        with_reward = data.get('with_reward')
        reward = data.get('reward')
        age_group_from = data.get('age_group_from')
        age_group_to = data.get('age_group_to')
        restriction = data.get('restriction')
        status = "Nieuw"

        query = """
        INSERT INTO onderzoeken
        (titel, 
        status, 
        beschikbaar, 
        beschrijving, 
        begindatum, 
        einddatum, 
        onderzoek_type, 
        locatie, 
        met_beloning, 
        beloning, 
        leeftijd_doelgroep_van, 
        leeftijd_doelgroep_tot, 
        beperking, 
        organisatie_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        return self.insert_one(query,
                                title, status, available, description, start_date,
                                end_date, research_type, location, with_reward,
                                reward, age_group_from, age_group_to, restriction, id)

    def update_research(self, data, research_id, id):
        title = data.get('title')
        available = data.get('available', 0)
        description = data.get('description')
        start_date = data.get('start_date')
        end_date = data.get('end_date')
        with_reward = data.get('with_reward')
        reward = data.get('reward')
        current_status = self.get_current_research_status(research_id)
        status = "Gesloten" if data.get("status") == "Gesloten" else current_status["status"]

        query = """
        UPDATE onderzoeken
        SET
        titel = ?, 
        status = ?,
        beschikbaar = ?, 
        beschrijving = ?, 
        begindatum = ?, 
        einddatum = ?,
        met_beloning = ?, 
        beloning = ?, 
        status = ?
        WHERE onderzoek_id = ?
        AND organisatie_id = ?;
        """
        return self.update(query,
                           title, status, available, description, start_date, end_date,
                           with_reward, reward, status, research_id, id)
    
    def get_current_research_status(self, research_id):
        query = """
        SELECT status
        FROM onderzoeken
        WHERE onderzoek_id = ?
        """
        return self.fetch_one(query, research_id)
        
    def update_research_status(self, data, research_id):
        status = data.get("status", "Nieuw")
        
        query = """
        UPDATE onderzoeken
        SET 
        status = ?
        WHERE onderzoek_id = ?;
        """
        return self.update(query, status, research_id)
    
    def delete_research(self, research_id, id):
        query = """
        DELETE FROM onderzoeken 
        WHERE onderzoek_id = ?
        AND organisatie_id = ?
        """
        return self.delete(query, research_id, id)