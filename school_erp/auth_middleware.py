from channels.exceptions import DenyConnection
from channels.middleware import BaseMiddleware
from django.conf import settings
from rest_framework_simplejwt.tokens import UntypedToken
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from channels.db import database_sync_to_async

import jwt


User = get_user_model()


@database_sync_to_async
def get_user(user_id):
    try:
        return User.objects.get(id=user_id)
    except User.DoesNotExist:
        return AnonymousUser()
    
class JWTHeaderAuthMiddleware(BaseMiddleware):

    async def __call__(self, scope, receive, send):

        headers = dict(scope["headers"])
        auth_header = headers.get(b"authorization")

        if not auth_header:
            raise DenyConnection("Authorization header missing")

        try:
            auth_header = auth_header.decode()
            token = auth_header.split(" ")[1]

            UntypedToken(token)

            decoded_data = jwt.decode(
                token,
                settings.SECRET_KEY,
                algorithms=["HS256"],
            )

            user = await get_user(decoded_data["user_id"])

            if user.is_anonymous:
                raise DenyConnection("Invalid user")

            scope["user"] = user

        except Exception:
            raise DenyConnection("Invalid or expired token")

        return await super().__call__(scope, receive, send)
