from models.model import Model


class DisabilityModel(Model):
    
    def get_disabilities(self):
        query = """
        SELECT *
        FROM beperkingen
        """
        return self.fetch_all(query)