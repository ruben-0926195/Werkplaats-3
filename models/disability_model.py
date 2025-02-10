from models.model import Model

class DisabilityModel(Model):
    
    def get_disabilities(self):
        try:
            query = "SELECT beperking_id, beperking_naam, beperking_categorie FROM beperkingen"
            return self.fetch_all(query)
        except Exception as e:
            print(f"Error: {e}")
            return None