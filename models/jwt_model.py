from models.model import Model


class JWTModel(Model):
        
    def add_to_blacklist(self, jti):
        query = """
        INSERT INTO jwt_blacklist (jwt_id)
        VALUES (?);
        """
        return self.insert_one(query, jti)
    
    def get_from_blacklist(self, jti):
        query = """
        SELECT jwt_id
        FROM jwt_blacklist
        WHERE jwt_id = ?;
        """
        return self.fetch_one(query, jti)