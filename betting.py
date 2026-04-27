def place_bet(balance):
  bet = int(input(f'Balance is {balance}! Enter a Bet '))

  while (bet<0)| (bet> balance):
    bet = int(input('invalid, Enter a Bet '))
  return bet

def settle(balance, bet, result):
  if result == 'player_win':
    balance += bet
    print(f'Player won, balance increased by ${bet} to ${balance}')
  if result == 'house_win':
    balance -= bet
    print(f'Player lost, balance decreased by ${bet} to ${balance}')
  if result == 'blackjack':
    bjbet = bet * 1.5
    balance += bjbet
    print(f'Player won blackjack, balance increased by ${bjbet} to ${balance}')
  if result == 'tie':
    print(f'Tie, no change to balance at ${balance}')
  return balance