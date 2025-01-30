from models.model import Model
from utils import verify_plain_text


class OrganizationModel(Model):
    
    def check_organization_login(self, email, password):
        query = """
        SELECT *
        FROM organisaties
        WHERE email = ?;
        """
        
        result = self.fetch_one(query, email)
        if result:
            if verify_plain_text(password, result["wachtwoord"]):
                return result
        return None