from models.model import Model


class UserModel(Model):
    
    def check_user_login(self, email, password, role):
        query = """
        SELECT *
        FROM gebruikers
        WHERE email = ?
        AND wachtwoord = ?
        """
        
        if role == "admin":
            query += " AND beheerder = 1;"
        else:
            query += ";"
        return self.fetch_one(query, email, password)