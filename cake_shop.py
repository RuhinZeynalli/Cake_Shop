import time
import random

class Cake:
    def __init__(self, name, ingredients, price):
        self.name = name
        self.ingredients = ingredients
        self.price = price

    def __str__(self):
        return f"{self.name} ({', '.join(self.ingredients)}) - {self.price}$"


class Seller:
    def __init__(self, name, cakes):
        self.name = name
        self.cakes = cakes

    def greet(self):
        print(f"{self.name}: Good afternoon! Welcome to the Cake Shop.")
        time.sleep(3)

    def answer_how_are_you(self):
        print(f"{self.name}: I'm doing well, thank you! And you?")
        time.sleep(3)

    def react_to_answer(self):
        print(f"{self.name}: That's good to hear. Are you looking for something special today?")
        time.sleep(4)

    def recommend_cake(self):
        print(f"{self.name}: I recommend our special {self.cakes[2].name}, it's very popular!")
        time.sleep(3)
        print(f"{self.name}: But we also have other cakes: ")
        for cake in self.cakes:
            print(f"  -- {cake}")
        time.sleep(4)

    def explain_ingredients(self, cake):
        print(f"{self.name}: The {cake.name} is made of {', '.join(cake.ingredients)}.")
        time.sleep(4)

    def ask_payment_method(self):
        print(f"{self.name}: Would you like to pay by card or cash?")
        time.sleep(4)

    def process_payment(self, cake, buyer, method):
        print(f"{self.name}: Processing your {method} payment", end="")
        time.sleep(3)
        for _ in range(3):
            time.sleep(1.5)
            print(".", end="", flush=True)
        time.sleep(1)
        buyer.money -= cake.price
        print(f"{self.name}: Payment successful! You paid {cake.price}$. Remaining balance: {buyer.money}$.")


class Buyer:
    def __init__(self, name, money):
        self.name = name
        self.money = money

    def greeting(self):
        print(f"{self.name}: Good afternoon!")
        time.sleep(3)

    def ask_how_are_you(self):
        print(f"{self.name}: How are you today?")
        time.sleep(3)

    def answer_how_are_you(self):
        print(f"{self.name}: I'm fine, thank you!")
        time.sleep(3)

    def ask_recommendation(self):
        print(f"{self.name}: What cake would you recommend?")
        time.sleep(3)

    def decide_to_buy(self, cakes):
        chosen_cake = random.choice(cakes)
        print(f"{self.name}: Mmm... they all look delicious, I take the {chosen_cake.name}.")
        time.sleep(4)
        return chosen_cake

    def ask_ingredients(self, cake):
        print(f"{self.name}: Before I decide, could you tell me what is inside the {cake.name}?")
        time.sleep(4)

    def choose_payment(self):
        method = random.choice(["card", "cash"])
        print(f"{self.name}: I will pay by {method}.")
        time.sleep(3)
        return method


def main():
    cake1 = Cake("Napoleon", ["pastry", "cream", "butter"], 15)
    cake2 = Cake("Honey Cake", ["honey", "sour cream", "flour"], 12)
    cake3 = Cake("Chocolate Cake", ["chocolate", "eggs", "sugar"], 18)
    cake4 = Cake("Fruit Cake", ["fruits", "whipped cream", "sponge"], 20)

    seller = Seller("Seller", [cake1, cake2, cake3, cake4])
    buyer = Buyer("Customer", 30)

    print("=== Welcome to the Cake Shop! ===")
    time.sleep(2)

    buyer.greeting()
    seller.greet()

    buyer.ask_how_are_you()
    seller.answer_how_are_you()

    buyer.answer_how_are_you()
    seller.react_to_answer()

    buyer.ask_recommendation()
    seller.recommend_cake()

    chosen_cake = buyer.decide_to_buy(seller.cakes)
    buyer.ask_ingredients(chosen_cake)
    seller.explain_ingredients(chosen_cake)

    seller.ask_payment_method()
    method = buyer.choose_payment()
    seller.process_payment(chosen_cake, buyer, method)

    print("\n=== Thank you for your purchase! ===")


if __name__ == "__main__":
    main()
