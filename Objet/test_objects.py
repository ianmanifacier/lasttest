# %% [markdown]
# ### # Écrivez une fonction qui récupère toutes les valeurs d'un objet

# %%
# Cas d'usage : Récupération des scores d'un joueur
scores = {"level1": 100, "level2": 85, "level3": 95}


def get_values(score_dict):
    """Returns a list of values from the score dictionary."""
    if not isinstance(score_dict, dict):
        raise ValueError("Input must be a dictionary")
        # dict(score_dict)
    return [value for key, value in score_dict.items()]


print(get_values(scores))  # [100, 85, 95]


def test_answer1():
    scores = {"level1": 100, "level2": 85, "level3": 95}
    assert get_values(scores) == [100, 85, 95]


# %%
### # Écrivez une fonction qui transforme les valeurs d'un objet

# %%
# Cas d'usage : Conversion de prix en euros vers dollars
prices_in_euros = {"book": 20, "pen": 5, "notebook": 10}
to_dollars = lambda euros: euros * 1.1


def transform_values(dictionary, func):
    """Applies a function to the values of a dictionary and returns a new dictionary."""
    return {key: func(value) for key, value in dictionary.items()}


print(transform_values(prices_in_euros, to_dollars))
# { "book": 22.0, "pen": 5.5, "notebook": 11.0 }


# %%
def test_answer2():
    expected = {"book": 22.0, "pen": 5.5, "notebook": 11.0}
    assert transform_values(prices_in_euros, to_dollars) == expected


# %% [markdown]
# ### # Écrivez une fonction qui fusionne deux objets en sommant les valeurs numériques communes

# %%
### # Écrivez une fonction qui fusionne deux objets en sommant les valeurs numériques communes

# %%
# Cas d'usage : Fusion des ventes mensuelles de deux magasins
store1_sales = {"january": 1000, "february": 1200, "march": 900}
store2_sales = {"january": 800, "february": 950, "march": 1100}


def merge_objects(obj1, obj2):
    """Merges two dictionaries by summing the values of common keys."""
    merged = obj1.copy()
    for key, value in obj2.items():
        if key in merged:
            merged[key] += value
        else:
            merged[key] = value
    return merged


print(merge_objects(store1_sales, store2_sales))
# { "january": 1800, "february": 2150, "march": 2000 }


# %%
def test_answer3():
    expected = {"january": 1800, "february": 2150, "march": 2000}
    assert merge_objects(store1_sales, store2_sales) == expected


# %% [markdown]
# ### # Écrivez une fonction qui filtre un objet selon une condition sur les valeurs

# %%
# Cas d'usage : Filtrage des produits en rupture de stock
inventory = {"laptop": 0, "smartphone": 5, "tablet": 0, "headphones": 8}


def filter_object(dictionary, condition):
    """Filters a dictionary based on a condition applied to its values."""
    return {key: value for key, value in dictionary.items() if condition(value)}


print(filter_object(inventory, lambda stock: stock == 0))
# { "laptop": 0, "tablet": 0 }


# %%
def test_answer4():
    expected = {"laptop": 0, "tablet": 0}
    assert filter_object(inventory, lambda stock: stock == 0) == expected


# %% [markdown]
# ### # Écrivez une fonction qui convertit un objet plat en objet imbriqué en utilisant les points comme séparateurs

# %%
# Cas d'usage : Configuration d'une application
flat_config = {
    "app.name": "MyApp",
    "app.version": "1.0.0",
    "database.host": "localhost",
    "database.port": 5432,
}


def flat_to_nested(flat_dict):
    nested_dict = {}

    for key, value in flat_dict.items():
        parts = key.split(".")
        current = nested_dict

        # Traverse/create the nested structure
        for part in parts[:-1]:
            current = current.setdefault(part, {})

        # Assign the final value
        current[parts[-1]] = value

    return nested_dict


print(flat_to_nested(flat_config))
# {
#     'app': { 'name': 'MyApp', 'version': '1.0.0' },
#     'database': { 'host': 'localhost', 'port': 5432 }
# }


# %%
def test_answer5():

    expected = {
        "app": {"name": "MyApp", "version": "1.0.0"},
        "database": {"host": "localhost", "port": 5432},
    }
    assert flat_to_nested(flat_config) == expected


# %% [markdown]
# ### # Écrivez une fonction qui trouve les clés d'un objet ayant une valeur spécifique

# %%
# Cas d'usage : Recherche des produits en rupture de stock
product_stock = {"laptop": 0, "mouse": 5, "keyboard": 0, "monitor": 3}


def find_keys_by_value(dictionary, target_value):
    """Returns a list of keys from the dictionary that have the specified target value."""
    return [key for key, value in dictionary.items() if value == target_value]


print(find_keys_by_value(product_stock, 0))
# ["laptop", "keyboard"]


# %%
def test_answer6():
    expected = ["laptop", "keyboard"]
    assert find_keys_by_value(product_stock, 0) == expected


# %%
# Cas d'usage : Création d'un objet de scores à partir de noms de joueurs et leurs points
player_names = ["Alice", "Bob", "Charlie"]
scores = [100, 85, 90]


def create_object_from_arrays(keys, values):
    """Creates a dictionary by zipping together two lists: one of keys and one of values."""
    return dict(zip(keys, values))


print(create_object_from_arrays(player_names, scores))
# { "Alice": 100, "Bob": 85, "Charlie": 90 }


# %%
def test_answer7():
    expected = {"Alice": 100, "Bob": 85, "Charlie": 90}
    assert create_object_from_arrays(player_names, scores) == expected


# %% [markdown]
# ### # Écrivez une fonction qui compte les occurrences de valeurs dans un objet

# %%
# Cas d'usage : Analyse des statuts de commandes
order_statuses = {
    "order1": "pending",
    "order2": "delivered",
    "order3": "pending",
    "order4": "cancelled",
    "order5": "pending",
}


def count_values(dictionary):
    """Counts the occurrences of each value in the dictionary and returns a new dictionary with these counts."""
    counts = {}
    for value in dictionary.values():
        counts[value] = counts.get(value, 0) + 1
    return counts


print(count_values(order_statuses))
# { "pending": 3, "delivered": 1, "cancelled": 1 }


# %%
def test_answer8():
    expected = {"pending": 3, "delivered": 1, "cancelled": 1}
    assert count_values(order_statuses) == expected


# %% [markdown]
# ### # Écrivez une fonction qui extrait certaines propriétés d'un objet

# %%
# Cas d'usage : Extraction des informations publiques d'un profil
user_profile = {
    "name": "Jean Martin",
    "email": "jean@email.com",
    "password": "secret123",
    "age": 35,
    "address": "123 rue Principal",
}
public_info = ["name", "age"]


def extract_properties(dictionary, keys):
    """Extracts specified keys and their values from a dictionary and returns a new dictionary."""
    return {key: dictionary[key] for key in keys if key in dictionary}


print(extract_properties(user_profile, public_info))
# { "name": "Jean Martin", "age": 35 }


# %%
def test_answer9():
    expected = {"name": "Jean Martin", "age": 35}
    assert extract_properties(user_profile, public_info) == expected


# %% [markdown]
# ### # Écrivez une fonction qui trie les propriétés d'un objet par valeur

# %%
# Cas d'usage : Tri des scores de joueurs
player_scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "David": 95}


def sort_object_by_value(obj):
    return dict(sorted(obj.items(), key=lambda item: item[1]))


print(sort_object_by_value(player_scores))
# { "Charlie": 78, "Alice": 85, "Bob": 92, "David": 95 }


# %%
def test_answer10():
    expected = {"Charlie": 78, "Alice": 85, "Bob": 92, "David": 95}
    assert sort_object_by_value(player_scores) == expected


# %% [markdown]
# ### # Écrivez une fonction qui trouve la valeur maximale dans un objet de nombres

# %%
# Cas d'usage : Recherche du meilleur score dans un jeu
game_scores = {"level1": 850, "level2": 920, "level3": 880, "level4": 1020}


def find_max_value(dictionary):
    """Finds and returns the maximum value in a dictionary."""
    return max(dictionary.values())


print(find_max_value(game_scores))  # 1020


# %%
def test_answer11():
    assert find_max_value(game_scores) == 1020


# %% [markdown]
# ### # Écrivez une fonction qui créé un objet à partir d'un tableau de paires clé-valeur

# %%
# Cas d'usage : Création d'un catalogue de produits
product_pairs = [["pommes", 2.5], ["bananes", 1.8], ["oranges", 2.2]]


def create_object_from_pairs(pairs):
    """Creates a dictionary from a list of [key, value] pairs."""
    return dict(pairs)


print(create_object_from_pairs(product_pairs))
# { "pommes": 2.5, "bananes": 1.8, "oranges": 2.2 }


# %%
def test_answer12():
    expected = {"pommes": 2.5, "bananes": 1.8, "oranges": 2.2}
    assert create_object_from_pairs(product_pairs) == expected


# %% [markdown]
# ### # Écrivez une fonction qui recherche une valeur dans un objet imbriqué

# %%
# Cas d'usage : Recherche dans une structure de données de configuration
config = {
    "app": {
        "name": "MonApp",
        "settings": {"theme": "dark", "notifications": {"email": True, "push": False}},
    }
}

debug = True


def debug_print(debug_message):
    if debug:
        print(debug_message)


def find_value_in_object(config, search_value):
    """Recursively searches for keys in a nested dictionary that have a specific value."""

    def search(dictionary, search_value, keys=[], found=False):

        for key, value in dictionary.items():

            new_keys = keys.copy()
            new_keys.append(key)
            debug_print(f"searching in: {key}, current keys: {new_keys}")

            if value == search_value:
                found = True
                debug_print(f"found {search_value} at: {new_keys}")
                return new_keys, found
            elif isinstance(value, dict):
                new_keys, found = search(value, search_value, new_keys, found)
                if found:
                    return new_keys, found
            else:
                debug_print(f"NOT found at: {new_keys}")

        return [], found

    keys_list, found = search(config, search_value)
    print("new keys:", keys_list)
    return keys_list


print(find_value_in_object(config, "dark"))  # ["app", "settings", "theme"]


# %%
def test_answer13():
    expected = ["app", "settings", "theme"]
    assert find_value_in_object(config, "dark") == expected


# %% [markdown]
# ### # Écrivez une fonction qui groupe les objets par une propriété spécifique

# %%
# Cas d'usage : Groupement d'étudiants par niveau
students = [
    {"name": "Alice", "level": "Débutant"},
    {"name": "Bob", "level": "Intermédiaire"},
    {"name": "Charlie", "level": "Débutant"},
    {"name": "David", "level": "Avancé"},
]


def group_by_property(students, category):
    groups = {}
    for student in students:
        value_in_category = student[category]
        group: list = groups.get(
            value_in_category, []
        )  # We get the current group for this category value, or create an empty list if it doesn't exist
        group.append(student)  # We add the current student to the group
        groups[value_in_category] = (
            group  # we update the groups with the new group for this category value
        )

    return groups


print(group_by_property(students, "level"))
# {
#   "Débutant": [
#     { "name": "Alice", "level": "Débutant" },
#     { "name": "Charlie", "level": "Débutant" }
#   ],
#   "Intermédiaire": [{ "name": "Bob", "level": "Intermédiaire" }],
#   "Avancé": [{ "name": "David", "level": "Avancé" }]
# }


# %%
def test_answer14():
    expected = {
        "Débutant": [
            {"name": "Alice", "level": "Débutant"},
            {"name": "Charlie", "level": "Débutant"},
        ],
        "Intermédiaire": [{"name": "Bob", "level": "Intermédiaire"}],
        "Avancé": [{"name": "David", "level": "Avancé"}],
    }
    assert group_by_property(students, "level") == expected


# %% [markdown]
# ### # Écrivez une fonction qui vérifie si un objet correspond à un schéma spécifique

# %%
user_schema = {"name": "string", "age": "number", "email": "string"}
user_input = {"name": "Marie", "age": 25, "email": "marie@email.com"}


def validate_object(obj, schema):

    for key, value_type in schema.items():
        if key not in obj:
            return False
        if value_type == "string" and not isinstance(obj[key], str):
            return False
        if value_type == "number" and not isinstance(obj[key], (int, float)):
            return False
        if value_type == "email" and "@" not in obj[key]:
            return False
    return True


print(validate_object(user_input, user_schema))  # True


# %%
def test_answer16():
    assert validate_object(user_input, user_schema) == True


# %% [markdown]
# ### # Écrivez une fonction qui compare les modifications entre deux objets

# %%
# Cas d'usage : Suivi des modifications d'un profil utilisateur
old_profile = {"name": "Jean Dupont", "email": "jean@email.com", "age": 30}
new_profile = {
    "name": "Jean Dupont",
    "email": "jean.dupont@email.com",
    "age": 31,
    "phone": "0123456789",
}


def compare_differences(old_profile, new_profile):
    differences = {}
    all_keys = set(old_profile.keys()) | set(new_profile.keys())

    for key in all_keys:
        old_value = old_profile.get(key)
        new_value = new_profile.get(key)

        if old_value != new_value:
            if key in old_profile and key in new_profile:
                differences[key] = {
                    "type": "modified",
                    "old": old_value,
                    "new": new_value,
                }
            elif key in old_profile:
                differences[key] = {"type": "removed", "old": old_value}
            else:
                differences[key] = {"type": "added", "new": new_value}

    return differences


print(compare_differences(old_profile, new_profile))
# {
#     "email": { "type": "modified", "old": "jean@email.com", "new": "jean.dupont@email.com" },
#     "age": { "type": "modified", "old": 30, "new": 31 },
#     "phone": { "type": "added", "new": "0123456789" }
# }


# %%
def test_answer17():
    expected = {
        "email": {
            "type": "modified",
            "old": "jean@email.com",
            "new": "jean.dupont@email.com",
        },
        "age": {"type": "modified", "old": 30, "new": 31},
        "phone": {"type": "added", "new": "0123456789"},
    }
    assert compare_differences(old_profile, new_profile) == expected
