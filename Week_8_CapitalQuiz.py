import requests
import random


class CountryAPI:

    def get_countries(self):
        url = "https://countries.dev/countries"

        try:
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            data = response.json()

        except requests.exceptions.RequestException as error:
            print("API Error:", error)
            return []

        countries = []

        for item in data:
            if not isinstance(item, dict):
                continue

            name = item.get("name")
            capital = item.get("capital")

            if name and capital:
                countries.append((name, capital))

        return countries


class CountryQuiz:

    def __init__(self):
        self.countries = CountryAPI().get_countries()
        self.score = 0

    def ask_question(self, country, capital):

        wrong_answers = [
            cap for name, cap in self.countries
            if cap.lower() != capital.lower()
        ]

        options = random.sample(wrong_answers, 3) + [capital]
        random.shuffle(options)

        print(f"\nWhat is the capital of {country}?")

        for i, option in enumerate(options, 1):
            print(f"{i}. {option}")

        while True:
            try:
                answer = int(input("Your choice (1-4): "))

                if 1 <= answer <= 4:
                    break

                print("Enter a number between 1 and 4.")

            except ValueError:
                print("Enter a valid number.")

        if options[answer - 1].lower() == capital.lower():
            print("Correct!")
            self.score += 1
        else:
            print(f"Wrong! The answer is {capital}.")

    def play(self):

        if len(self.countries) < 5:
            print("Not enough countries loaded. Please try again.")
            return

        name = input("Enter your name: ")

        print(f"\nWelcome {name}! Let's start the quiz.")

        questions = random.sample(self.countries, 5)

        for country, capital in questions:
            self.ask_question(country, capital)

        print(f"\nQuiz finished, {name}!")
        print(f"Your score: {self.score}/5")


game = CountryQuiz()
game.play()
