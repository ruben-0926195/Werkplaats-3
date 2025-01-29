from models.model import Model


class OrganizationModel(Model):
    def get_organization(self, organization_id):
        query = """
        SELECT *
        FROM organisaties
        WHERE organisatie_id = ?;
        """
        try:
            result = self.fetch_one(query, organization_id)
            if result:
                return {
                    "data": result,
                    "message": "Organization found"
                }, 200
            else:
                return {
                    "data": None,
                    "message": "Organization not found"
                }, 404
        except Exception:
            return {
                "data": None,
                "message": "An internal server error occurred"
            }, 500

    def get_organizations(self):
        query = """
           SELECT *
           FROM organisaties;
           """
        try:
            result = self.fetch_all(query)
            if result:
                return {
                    "data": result,
                    "message": "Organization found"
                }, 200
            else:
                return {
                    "data": None,
                    "message": "Organization not found"
                }, 404
        except Exception:
            return {
                "data": None,
                "message": "An internal server error occurred"
            }, 500