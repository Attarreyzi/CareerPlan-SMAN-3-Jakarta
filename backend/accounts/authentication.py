from rest_framework.authentication import SessionAuthentication

class CsrfExemptSessionAuthentication(SessionAuthentication):
    """
    SessionAuthentication without CSRF enforcement for Single Page App REST API.
    """
    def enforce_csrf(self, request):
        return

