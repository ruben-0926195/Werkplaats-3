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

COMPONENTS_ROUTES = {
    "components.navbar"
}

API_ROUTES = {
    "api_organization.get_all_organization",
    "api_organization.get_organization",
    "api_organization.add_organization",
    "api_organization.update_organization",
    "api_organization.delete_organization",
    "api_research.get_all_research",
    "api_research.get_research",
    "api_research.add_research",
    "api_research.update_research",
    "api_research.delete_research",
    "api_user.get_all_user",
    "api_user.get_user",
    "api_user.add_user",
    "api_user.update_user",
    "api_user.delete_user"
}

PROTECTED_ROUTES = USER_ROUTES | ORGANIZATION_ROUTES | ADMIN_ROUTES | COMPONENTS_ROUTES | API_ROUTES