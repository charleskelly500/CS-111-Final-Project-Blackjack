import random
suits= ['♣', '♠', '♦', '♥']
def random_shuffle():
  suits= ['♣', '♠', '♦', '♥']
  values = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
  deck = []

  for i in suits:
    for j in values:
      deck.append(i + ' ' + j)

  random.shuffle(deck)

  return deck