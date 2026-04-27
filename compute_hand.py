def compute_hand(hand):
  d = {'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':10,'Q':10,'K':10,'A':11}
  res = 0
  ace = 0 #how many ace in current hand
  for i in hand:
    rank = i[2:]
    res+=d[rank]
    if rank == 'A':
      ace += 1

  while res>21 and ace>0:
    res-=10
    ace-=1
  return res