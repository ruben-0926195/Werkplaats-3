from models.model import Model


class OrganizationModel(Model):
    
    def check_organization_login(self, email, password):
        query = """
        SELECT *
        FROM organisaties
        WHERE email = ?
        AND wachtwoord = ?;
        """
        return self.fetch_one(query, email, password)