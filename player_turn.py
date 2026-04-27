from compute_hand import compute_hand
from deal_card import deal_card
from print_hand import print_hand

def player_turn(deck, player):
    answer = input('hit or stand')
    while answer == 'hit':
        deal_card(deck, player)
        print_hand('Player', player)

        if compute_hand(player) > 21:
            print('Bust, house win')
            return True
        elif compute_hand(player) == 21:
            return False
        answer = input('hit or stand')
    return False