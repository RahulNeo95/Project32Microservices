import requests
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

class RemoteUser:
    def __init__(self, id, username, email):
        self.id = id
        self.username = username
        self.email = email
        self.is_authenticated = True

class RemoteJWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return None

        # Call accounts_service to validate token
        try:
            response = requests.get(
                'http://accounts-service:8001/api/accounts/validate/',
                headers={'Authorization': auth_header},
                timeout=5
            )
        except requests.exceptions.RequestException:
            raise AuthenticationFailed('Could not connect to accounts service.')

        if response.status_code != 200:
            raise AuthenticationFailed('Invalid or expired token.')

        user_data = response.json()
        user = RemoteUser(
            id=user_data['id'],
            username=user_data['username'],
            email=user_data['email']
        )
        return (user, auth_header)
