from compute_hand import compute_hand

def print_hand(name,hand):
  print(name+':', end = ' ')
  for i in hand:
    print(i,end=' ')
  print(f"   {compute_hand(hand)}")