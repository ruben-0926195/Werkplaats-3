from models.model import Model


class ResearchModel(Model):
        
    def get_research(self, research_id):
        query = """
        SELECT *
        FROM onderzoeken
        WHERE onderzoek_id = ?;
        """
        return self.fetch_one(query, research_id)

    def get_researches(self):
        query = """
           SELECT titel, status_id, beschikbaar, begindatum, einddatum, onderzoek_type_id, locatie, met_beloning,
           beloning, leeftijd_doelgroep_van, leeftijd_doelgroep_tot, beperking_categorie_id, organisatie_id
           FROM onderzoeken;
           """
        return self.fetch_all(query)