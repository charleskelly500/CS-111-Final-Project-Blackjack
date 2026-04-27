from random_shuffle import random_shuffle
deck = random_shuffle()
Charles = []
def deal_card(deck, player):
    card = deck.pop()
    player.append(card)