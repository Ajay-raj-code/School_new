from django.core.management.base import BaseCommand
from .models import Permission
from .permission_config import ACTIONS, ENTITIES

class Command(BaseCommand):
    help = "Auto-generate permissions"

    def handle(self, *args, **kwargs):
        permissions = []

        for action in ACTIONS:
            for entity in ENTITIES:
                name = f"{action}_{entity}"
                description = f"Can {action} {entity.replace('_', ' ')}"

                permissions.append(
                    Permission(
                        name=name,
                        description=description
                    )
                )

        Permission.objects.bulk_create(
            permissions,
            ignore_conflicts=True  # avoids duplicates
        )

        self.stdout.write(
            self.style.SUCCESS("✅ Permissions generated successfully")
        )
