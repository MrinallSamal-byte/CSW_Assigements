import random

deck = list(range(52))
random.shuffle(deck)

dealt_cards = deck[:5]
print(f"Dealt cards: {dealt_cards}")
