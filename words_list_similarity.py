import spacy
import random
nlp = spacy.load("en_core_web_lg")

# Définir une liste de mots secrets
secret_words_list = [nlp("new"), nlp("yellow"), nlp("moon"), nlp("music")]

# Sélection d'un mot secret au hasard dans la liste
secret_word = random.choice(secret_words_list)

# Initialiser la boucle de jeu
proximity = 0
given_words_list = []  

while proximity < 100:
    # Demander un mot à l'utilisateur
    given_word = nlp(input("What is your word? "))

    # Stocker le mot donné dans une liste
    given_words_list.append(given_word.text)

    # Utiliser similarity pour déterminer la proximité sémantique
    proximity = secret_word.similarity(given_word) * 100
    print(f"Ton mot a une proximité de {proximity:.1f}%")
    
    # Selon la proximité, lui dire s'il est chaud , froid ou s'il a gagné
    if proximity <= 33:
        print(f"Tu es froid. Voici la liste des mots déjà utilisés : {given_words_list}")
    elif proximity <= 66:
        print(f"Tu es tiède. Voici la liste des mots déjà utilisés : {given_words_list}")
    elif proximity < 100: 
        print (f"tu es chaud. Voici la liste des mots déjà utilisés : {given_words_list}")
    else:
        print ("tu as gagné !")

    

