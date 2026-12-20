import questionary

questions = [
    ("How do you spend your free time?", {
        "Relax at home": 10,
        "Hang out with friends": 20,
        "Try something new": 30,
        "Go on an adventure": 40
    }),

    ("How do you handle a difficult situation?", {
        "Stay calm and wait": 10,
        "Ask someone for advice": 20,
        "Think of a creative solution": 30,
        "Face it head-on": 40
    }),

    ("Pick a place to explore:", {
        "A peaceful forest": 10,
        "A sunny beach": 20,
        "A busy city": 30,
        "A mysterious cave": 40
    }),

    ("What is your biggest strength?", {
        "Being patient": 10,
        "Being caring": 20,
        "Being clever": 30,
        "Being brave": 40
    }),

    ("Your friends would describe you as...", {
        "Chill": 10,
        "Kind": 20,
        "Funny": 30,
        "Confident": 40
    }),

    ("Choose a weekend activity:", {
        "Watching movies": 10,
        "Going for a walk": 20,
        "Playing games": 30,
        "Trying an exciting activity": 40
    }),

    ("What do you do when plans change?", {
        "Go with the flow": 10,
        "Make sure everyone is okay": 20,
        "Come up with a new plan": 30,
        "Turn it into an adventure": 40
    }),

    ("Choose a snack:", {
        "Something simple": 10,
        "Something sweet": 20,
        "Something unusual": 30,
        "Something spicy": 40
    }),

    ("What motivates you most?", {
        "Peace and comfort": 10,
        "Helping others": 20,
        "Learning new things": 30,
        "Achieving a big goal": 40
    }),

    ("Pick a superpower:", {
        "Healing": 10,
        "Invisibility": 20,
        "Super intelligence": 30,
        "Super strength": 40
    })
]

results = [
    (100, 129, "Pikachu"),
    (130, 159, "Eevee"),
    (160, 189, "Bulbasaur"),
    (190, 219, "Squirtle"),
    (220, 249, "Charmander"),
    (250, 279, "Jigglypuff"),
    (280, 309, "Meowth"),
    (310, 339, "Snorlax"),
    (340, 369, "Gengar"),
    (370, 400, "Mewtwo")
]

descriptions = {
    "Pikachu": "You're energetic, friendly, and bring excitement wherever you go!",
    "Eevee": "You're curious, adaptable, and full of possibilities.",
    "Bulbasaur": "You're thoughtful, caring, and dependable.",
    "Squirtle": "You're calm, playful, and know how to enjoy the moment.",
    "Charmander": "You're bold, adventurous, and ready for a challenge.",
    "Jigglypuff": "You're expressive, creative, and love making people smile.",
    "Meowth": "You're clever, resourceful, and always have a plan.",
    "Snorlax": "You're relaxed, easygoing, and appreciate life's simple pleasures.",
    "Gengar": "You're playful, mischievous, and full of surprises.",
    "Mewtwo": "You're independent, observant, and enjoy thinking deeply."
}

total = 0

print("Which Kanto Pokémon Are You?")
print("Answer 10 questions to find out!\n")

for question, choices in questions:
    answer = questionary.select(
        question,
        choices=list(choices.keys())
    ).ask()

    if answer is None:
        print("Quiz cancelled.")
        break

    total += choices[answer]

else:
    print(f"\nYour total score is {total} points!")

    for minimum, maximum, pokemon in results:
        if minimum <= total <= maximum:
            print(f"\nYou are {pokemon}!")
            print(descriptions[pokemon])
            break
