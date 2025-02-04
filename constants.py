ROLES = {
    "ervaringsdeskundige",
    "organisatie",
    "admin"
}

USER_ROUTES = {
    "user.dashboard",
    "user.profile"
}

ORGANIZATION_ROUTES = {
    "organization.dashboard"
}

ADMIN_ROUTES = {
    "admin.dashboard"
}

API_ROUTES = {
    "api_organization.get_organization",
    "api_organization.update_organization",
    "api_organization.delete_organization",
    "api_research.get_researches",
    "api_research.get_research"
}

PROTECTED_ROUTES = USER_ROUTES | ORGANIZATION_ROUTES | ADMIN_ROUTES | API_ROUTES