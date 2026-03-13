# %% [markdown]
# ### Créez une fonction qui prend une chaîne de caractères en paramètre et retourne sa longueur après avoir supprimé tous les espaces.
#
# *Case d'usage possible: Validation de la longueur d'un tweet ou d'un message SMS*<br>**Entrée :** `"Bonjour le monde !"`<br>**Sortie attendue :** `16 caractères`


# %%
def string_length(text: str):
    text = text.replace(" ", "")  # remove spaces
    return len(text)  # return the text without spaces


# %% [markdown]
# Test:

# %%
text = "Bonjour le monde !"
print(string_length(text))

# %% [markdown]
# ### Développez une fonction qui accepte un prénom en paramètre et renvoie une salutation personnalisée en mettant la première lettre en majuscule.
#
# *Cas d'usage: Système de messagerie automatique ou e-mailing*\n**Entrée :** `"jean-pierre"`\n**Sortie attendue :** `"Bonjour Jean-Pierre"`


# %%
def salutation(first_name: str):
    return f"Bonjour {first_name}"


# %% [markdown]
# Test:

# %%
first_name = "Jean Pierre"
print(salutation(first_name))

# %% [markdown]
# ### Écrivez une fonction qui détermine si une chaîne de caractères se termine par un point d'exclamation.
#
# *Cas d'usage: Analyse de ton dans un service client*\n**Entrée :** `"Je suis très satisfait !"`\n**Sortie attendue :** `True`


# %%
def check_exclamation_ending(text: str, split=True):
    """Check that the function is ending with an exclamation point"""
    if split:
        text = text.split()  # removes white spaces by spliting the function
    return text[-1] == "!"


# %% [markdown]
# Test:

# %%
check_exclamation_ending("Je suis très satisfait !")

# %%
check_exclamation_ending("Je suis très satisfait ?")

# %% [markdown]
# With split on:

# %%
check_exclamation_ending(
    "Je suis très satisfait !    ", split=True
)  # white spaces are ignored

# %% [markdown]
# ### Écrivez une fonction qui inverse les mots dans un text
#
# *Case d'usage: Dans un système de traduction automatique, il est parfois nécessaire d'inverser l'ordre des mots pour s'adapter à la structure grammaticale de la langue cible. Par exemple, dans la traduction du français vers le japonais, où l'ordre des mots est fondamentalement différent. La fonction pourrait être utilisée comme étape préliminaire dans ce processus de traduction.*
#
# ```python
#
#
# # Résultat: "pomme une mange Je"


# %%
def reverse_words(sentence: str) -> str:
    words = sentence.split()
    words_reversed = reversed(words)
    reordered_sentence = " ".join(words_reversed)
    return reordered_sentence


# %%
french_phrase = "Je mange une pomme"
reversed_sentence = reverse_words(french_phrase)
print(reversed_sentence)

# %% [markdown]
# ### Écrivez une fonction qui compte le nombre d'occurrences d'une lettre dans une chaîne

# %% [markdown]
# Un méthode python existe déjà pour ça

# %%
"Je mange une pomme".count("o")


# %%
def occurence(text: str, character: str) -> int:
    """Looks for the number of times a character appears in a function
    - text: is the text we want to search through
    - character: is the character that we will be searching for"""
    return text.count(character)


# %% [markdown]
# Test:

# %%
occurence("Je mange une pomme", "o")

# %%
occurence("Je mange une pomme", "m")

# %%
occurence("Je mange une pomme", "z")

# %% [markdown]
# ### Écrivez une fonction qui convertit une chaîne en "camelCase"
#
# *Cas d'usage: Dans un système de migration de base de données, où les conventions de nommage diffèrent entre l'ancien et le nouveau système. Par exemple, lors de la conversion de noms de colonnes SQL (avec underscores) vers des propriétés JavaScript.*
#
# ```python
# sql_column_name = "user_first_name"
# javascript_property = to_camel_case(sql_column_name)
# # Transformation pour l'intégration dans le code : "userFirstName"


# %%
def to_camel_case(text: str) -> str:
    words = text.split("_")  # splits the string into a list of words
    camel_words = []  # initialize an empty list

    for word in words:
        if len(word) > 1:  # if the word are longer than 1 character
            word = (
                word.lower().capitalize()
            )  # capitalize the first letter of the word and set the rest to lower case
        else:
            word = word[0].upper()  # if the word is a single character

        camel_words.append(word)  # add the word to the list

    return "".join(
        camel_words
    )  # joins the words to create a single camelcase word (variable name)


# %%
text = "user_first_name"
to_camel_case(text)

# %%
text = "a_super_user_name"
to_camel_case(text)

# %%
text = "A_super_user_name_is_a_BLESSING"
to_camel_case(text)

# %% [markdown]
# ### Écrivez une fonction qui compte le nombre de voyelles dans une chaîne
#
# *Cas d'usage: Dans une application d'aide à l'apprentissage de la poésie, cette fonction peut servir à analyser la sonorité des vers et identifier les assonances. Cela aide les élèves à comprendre la structure phonétique des poèmes.*
#


# %%
def vowel_counter(text: str, single_occurence: bool = False) -> int:
    """counts the number of vowels (A, E, I, O, U et Y) in a string. The counter is non case sensitive."""
    text = text.lower()
    vowels = ["a", "e", "i", "o", "u", "y"]
    occurences: int = 0
    single_occurence_counter: int = 0
    for vowel in vowels:
        counts = text.count(vowel)
        occurences += counts
        if counts > 0:
            single_occurence_counter += 1

    if single_occurence:
        return single_occurence_counter

    return occurences


# %%
sentences = [
    "This  is a test sentence.",
    "This is another test sentence.",
    "This is yet another test sentence.",
    "This is a sentence with vowels.",
]

# %%
for sentence in sentences:
    print(
        f"'{sentence}' has {vowel_counter(sentence)} vowels and {vowel_counter(sentence, single_occurence=True)} unique vowels."
    )

# %% [markdown]
# ### Écrivez une fonction qui alterne majuscules et minuscules dans une chaîne
#
# *Cas d'usage: Dans un outil de génération de mots de passe mémorisables, cette fonction peut être utilisée pour créer des variantes visuellement distinctes d'un mot tout en conservant sa lisibilité.*


# %%
def alternate_upper_lower_case(text: str):
    """Takes a string and returns it with alternating upper and lower case letters."""
    result = ""
    for i, char in enumerate(text):
        if i % 2 == 0:
            result += char.upper()
        else:
            result += char.lower()
    return result


# %%
for sentence in sentences:
    print(alternate_upper_lower_case(sentence))

# %% [markdown]
# ### Écrivez une fonction qui supprime les caractères en double consécutifs
#
# *Cas d'usage: Dans un système de nettoyage de données pour un service client, cette fonction peut être utilisée pour corriger les erreurs de frappe courantes dans les messages des utilisateurs, notamment les répétitions de caractères dues à des touches maintenues trop longtemps.*
#


# %%
def remove_duplicates(text: str) -> str:
    """Takes a string and returns it with duplicate characters removed."""
    text_list = list(text)
    clean_text = ""
    previous_char = ""
    for char in text_list:
        if char != previous_char:
            clean_text += char
        previous_char = char
    return clean_text


# %%
message_utilisateur = "Bonjouuuur !!! J'ai besoiiiin d'aide...."
message_nettoye = remove_duplicates(message_utilisateur)
# Normalisation du texte : "Bonjour ! J'ai besoin d'aide."
print(f"Message normalisé : {message_nettoye}")

# %% [markdown]
# ### Écrivez une fonction qui extrait les initiales d'un nom complet
#
# *Cas d'usage: Dans un système de gestion des ressources humaines d'une grande entreprise, cette fonction est utilisée pour générer automatiquement des identifiants uniques pour les employés. Par exemple, lorsqu'un nouveau collaborateur rejoint l'entreprise*


# %%
def initiales(nom_complet: str, spacing: bool = False, dot: bool = False) -> str:
    """Takes a full name and returns the initials."""
    str_join = ""
    if dot:
        str_join = "."
    if spacing:
        str_join = str_join + " "
    words = nom_complet.split()
    initials = str_join.join([word[0].upper() for word in words])
    if dot:
        initials += "."
    return initials


# %%
nom_complet = "Jean Pierre Dupont"
initiales(nom_complet)

# %%
initiales("Alice Bob Charles", spacing=True)

# %%
initiales("Alice Bob Charles", spacing=True, dot=True)

# %% [markdown]
# ### Écrivez une fonction qui masque les caractères d'une chaîne sauf les N derniers
#
# *Cas d'usage: Dans une application bancaire sécurisée, cette fonction est essentielle pour l'affichage des données sensibles dans les relevés de compte et les rapports de transaction*
#
# ```python
# # Cas d'usage : Masquage partiel d'un numéro de carte bancaire
# card_number = "1234567890123456"
# print(mask_string(card_number, 4)) # "3456"
# ```


# %%
def mask_string(text: str, visible_end: int = 1, star_mask: bool = False) -> str:
    """Masks a string by replacing characters with a specified mask character, while keeping a certain number of characters visible at the start and end of the string."""
    masked_text = ""
    if star_mask:
        masked_text = "*" * (len(text) - visible_end)

    masked_text += text[-visible_end:]
    return masked_text


# %%
card_number = "1234 5678 9012 3456"

# %%
print(mask_string(card_number, 4))  # "3456"

# %%
print(mask_string(card_number, 4, star_mask=True))

# %% [markdown]
# ### Écrivez une fonction qui vérifie si une chaîne est un palindrome


# %%
def replace_accents(text: str) -> str:
    """Replaces accented characters in a string with their non-accented counterparts."""
    accent = ["é", "è", "ê", "à", "ù", "û", "ç", "ô", "î", "ï", "â"]
    sans_accent = ["e", "e", "e", "a", "u", "u", "c", "o", "i", "i", "a"]
    i = 0
    while i < len(accent):
        text = text.replace(accent[i], sans_accent[i])
        i += 1
    return text


# %%
def is_palindrome(text: str) -> bool:
    """Checks if a string is a palindrome, ignoring spaces and punctuation."""

    cleaned_text = ""
    for char in text:
        # We only take alphanumeric characters into account
        if char.isalnum():
            cleaned_text += char.lower()

    cleaned_text = replace_accents(cleaned_text)  # remove accents
    print(cleaned_text)  # for debugging purposes
    return cleaned_text == cleaned_text[::-1]


# %%
# Cas d'usage : Vérification d'un slogan publicitaire
text = "Eh ! ça va la vache ?"
print(is_palindrome(text))  # True

# %%
char = "hello world "
char.isalnum()

# %% [markdown]
# ### Écrivez une fonction qui trouve la plus longue séquence de caractères identiques


# %%
def longest_sequence(text: str) -> str:
    """Finds the longest same character sequence in a string."""
    max_length = 0
    current_length = 0
    longest_sequence = ""

    if len(text) == 0:
        return ""

    for i in range(len(text)):

        if i == 0 or text[i] == text[i - 1]:
            current_length += 1
            max_length = max(max_length, current_length)
            if max_length == current_length:
                longest_sequence = text[i - current_length + 1 : i + 1]
        else:
            current_length = 1

    return longest_sequence


# %%
input = "aaabbbbbcccc"
print(longest_sequence(input))  # "bbbbb"

# %% [markdown]
# ### Écrivez une fonction qui formate un texte en ajoutant des points de suspension


# %%
def truncate(description, max_length):
    """Truncates a string to a maximum length, adding ellipsis if necessary."""
    if len(description) <= max_length:
        return description
    return description[: max_length - 3] + "..."


# %%
# Cas d'usage : Formatage de descriptions pour une liste d'articles
description = "Ceci est une très longue description d'un produit"
print(truncate(description, 20))  # "Ceci est une très..."

# %% [markdown]
# ### Écrivez une fonction qui capitalise la première lettre de chaque mot


# %%
def capitalize_words(text: str) -> str:
    """Capitalizes the first letter of each word in a string."""
    words = text.split()
    capitalized_words = [word.capitalize() for word in words]
    return " ".join(capitalized_words)


# %%
# Cas d'usage : Formatage de titres d'articles
title = "bienvenue sur notre site web"
print(capitalize_words(title))  # "Bienvenue Sur Notre Site Web"

# %%
