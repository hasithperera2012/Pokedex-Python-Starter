import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)
# print(data[0])

# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.

# def names():
#     for i in range(len(data)):
#         first_name = data[i]["name"]
#         print(first_name)
# names()

# Add a language choice feature and print the pokemons name based on the user input

# def names():
#     language = input("Enter a language: ").lower()
#     for pokemon in data:    
#         pok_names = pokemon["name"][language]
#         print(pok_names)
# names()

# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user

def names():
    pokemon_type = input("Enter a pokemon type: ").lower()
    for pokemon in data:
        for the_type in pokemon["type"]:
            if the_type.lower() == pokemon_type:
                print(pokemon["name"]["english"])
names()

#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 

# search_name = input("Enter a pokemon name: ").strip().lower()
# found = False
# for pokemon in data:
#     eng_name = pokemon["name"]["english"]
#     if search_name in eng_name.lower():
#         print(eng_name)
#         found = True
# if not found:
#     print("Pokemon not found.")

#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!

# moves = open("./moves.json", encoding="utf8")
# moves_data = json.load(moves)

# search_name = input("Enter a pokemon name: ").lower()

# for pokemon in data:
#     if search_name == pokemon["name"]["english"].lower():
#         pokemon_types = pokemon["type"]
#         print(pokemon_types)

# for move in moves_data:
#     for pokemontype in pokemon_types:
#         if pokemontype == move["type"]:
#             print(move["ename"])
        