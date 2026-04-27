from initial_round import initial_round
from random_shuffle import random_shuffle
from deal_card import deal_card
from player_turn import player_turn
from house_turn import house_turn
from compute_hand import compute_hand

d = random_shuffle()
player = []
house = []

game_over = initial_round(d, player, house)

if not game_over:
    game_over = player_turn(d, player)

if not game_over:
    game_over = house_turn(d, house)

if not game_over:
    p = compute_hand(player)
    h = compute_hand(house)

    if p > h:
        print("player win")
    elif p < h:
        print("house win")
    else:
        print('Tie!')