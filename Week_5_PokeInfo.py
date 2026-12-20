import requests

base_url = "https://pokeapi.co/api/v2/"


def get_pokemon_info(name):
    url = f"{base_url}pokemon/{name.lower()}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        pokemon_name = data["name"].title()
        pokedex_number = data["id"]

        types = []
        for item in data["types"]:
            types.append(item["type"]["name"].title())

        species_url = data["species"]["url"]
        species_response = requests.get(species_url)

        if species_response.status_code == 200:
            species_data = species_response.json()
            generation = species_data["generation"]["name"]
            generation = generation.replace("-", " ").title()
        else:
            generation = "Unknown"

        print("\nPOKEMON INFORMATION")
        print(f"Name: {pokemon_name}")
        print(f"Pokedex Number: {pokedex_number}")
        print(f"Type: {', '.join(types)}")
        print(f"Generation: {generation}")

    else:
        print("Pokemon not found! Check the spelling.")


print("=== POKEMON INFO FINDER ===")
print("Enter a Pokemon name, or type 'exit' to quit.")

while True:
    name = input("\nEnter Pokemon name: ").strip()

    if name.lower() == "exit":
        print("Goodbye!")
        break

    if name:
        get_pokemon_info(name)
