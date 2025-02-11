from models.model import Model
from models import organization_model
from models.organization_model import OrganizationModel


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
        
        if role == "admin":
            query = """
            SELECT oz.*
            FROM onderzoeken oz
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
                return self.fetch_all(query, *args)
            return self.fetch_all(query)
        
        if role == "organisatie":
            query = """
            SELECT oz.*
            FROM onderzoeken AS oz
            INNER JOIN organisaties AS org ON org.organisatie_id = oz.organisatie_id
            WHERE org.email = ?
            """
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

    def create_research(self, **kwargs):
        user_email = kwargs.get("user_email")
        role = kwargs.get("role")

        data = kwargs.get('data', {})

        title = data.get('titel')
        status = data.get('status')
        available = data.get('beschikbaar', 0)
        description = data.get('beschrijving')
        start_date = data.get('begindatum')
        end_date = data.get('einddatum')
        research_type = data.get('onderzoek_type')
        location = data.get('locatie')
        with_reward = data.get('met_beloning')
        reward = data.get('beloning')
        age_group_from = data.get('leeftijd_doelgroep_van')
        age_group_to = data.get('leeftijd_doelgroep_tot')
        restriction = data.get('beperking')

        if role == "organisatie":
            om = OrganizationModel
            organization_id = om.get_organization_id_by_email(user_email=user_email)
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
            return self.insert_one(query, title, status, available, description, start_date, end_date,
                                   research_type, location, with_reward, reward, age_group_from,
                                   age_group_to, restriction, organization_id)
        return None