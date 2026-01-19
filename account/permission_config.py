ACTIONS = ["create", "update", "view", "delete"]

ENTITIES = [
    "it_team",
    "director",
    "manager",
    "admin_dipartment",
    "teacher",
    "driver",
    "parent",
    "student",
    "school",
]

def generate_permissions():
    return [
        f"{action}_{entity}"
        for action in ACTIONS
        for entity in ENTITIES
    ]


