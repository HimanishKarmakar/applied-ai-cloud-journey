import random  # if we want to import entire random library module
from random import choice # if we want to import a specific function

def coin_toss():
    coin = random.choice(["heads", "tails"])
    print(coin)

def random_number():
    number = random.randint(1, 10)
    print(number)

def card_shuffle():
    cards = ["jack", "queen", "king"]
    random.shuffle(cards)
    for card in cards:
        print(card)

# coin_toss()
# random_number()
card_shuffle()