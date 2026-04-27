from deal_card import deal_card
from print_hand import print_hand
from compute_hand import compute_hand

def initial_round(deck, player, house):
  deal_card(deck, player)
  deal_card(deck, house)
  deal_card(deck, player)
  deal_card(deck, house)
  print_hand('House',house)
  print_hand('Player',player)
  if compute_hand(house) == 21:
    print('BlackJack, house win')
    return True
  if compute_hand(player) == 21:
    print('BlackJack, player win')
    return True
  return False