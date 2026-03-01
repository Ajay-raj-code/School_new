"""
ASGI config for school_erp project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from chat.routing import websocket_urlpatterns
from .auth_middleware import JWTHeaderAuthMiddleware
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "school_erp.settings")

application = ProtocolTypeRouter(
    {
        "http": get_asgi_application(),
        "websocket": JWTHeaderAuthMiddleware(
            URLRouter(
                websocket_urlpatterns
            )
        )
    }
)
