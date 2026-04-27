from initial_round import initial_round
from random_shuffle import random_shuffle
from deal_card import deal_card
from player_turn import player_turn
from house_turn import house_turn
from compute_hand import compute_hand
from print_hand import print_hand
from print_hand import print_hand
from betting import place_bet, settle

balance = 100

playing = True

while balance > 0:
    bet = place_bet(balance) #asking bet

    d = random_shuffle() #round reset
    player = []
    house = []
    result = None  #winner?

    # 3. Play the rounds
    game_over = initial_round(d, player, house)

    if game_over:
        if compute_hand(player) == 21: #checking instant win condition
            result = 'blackjack'
        else:
            result = 'house_win'

    if not game_over:
        game_over = player_turn(d, player)
        if game_over:
            result = 'house_win'  #player lost

    if not game_over:
        game_over = house_turn(d, house)
        if game_over:
            result = 'player_win'  #player won

    if result is None: #comparing if no immediate winner
        p = compute_hand(player)
        h = compute_hand(house)
        if p > h:
            result = 'player_win'
        elif p < h:
            result = 'house_win'
        else:
            result = 'tie'

    balance = settle(balance, bet, result) #updating balance
    print(f"New Balance: ${balance}")
    print("-" * 20)

    if balance <= 0: #checking for another round
        print("Game Over! You're out of money.")
        break

    cont = input("Play another hand? (y/n): ")
    if cont.lower() != 'y':
        break

print("Thanks for playing!")