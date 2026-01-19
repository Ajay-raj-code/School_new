from django.db import migrations

def seed_permissions(apps, schema_editor):
    Permission = apps.get_model('account', 'Permission')

    ACTIONS = ["create", "update", "view", "delete"]
    ENTITIES = [
        "it_team", "director", "manager", "admin_dipartment",
        "teacher", "driver", "parent", "student", "school",
    ]

    for action in ACTIONS:
        for entity in ENTITIES:
            Permission.objects.get_or_create(
                name=f"{action}_{entity}",
                defaults={"description": f"{action} {entity}"}
            )

class Migration(migrations.Migration):

    dependencies = [
        ('account', '0002_seed_permissions'),  # ✅ FIXED
    ]

    operations = [
        migrations.RunPython(seed_permissions),
    ]
