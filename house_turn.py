from compute_hand import compute_hand
from deal_card import deal_card
from print_hand import print_hand

def house_turn(deck, house):
    while compute_hand(house) < 17:
        deal_card(deck, house)
        print_hand('house', house)

        if compute_hand(house) > 21:
            print('Bust, player win')
            return True
    return False