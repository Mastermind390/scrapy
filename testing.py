import random




def flip_da_coin():
    balance = 1000
    second_balance = 1000
    stake = 10
    try_times = balance / stake
    number_of_tries = 0

    number_of_head_wins = 0
    number_of_tail_wins = 0

    game = ['head', 'tail']
    com_choice = random.choice(game)
    user_choice = random.choice(game)
    second_user_choice = com_choice

    while number_of_tries < try_times and balance >= stake:
        number_of_tries += 1
        if user_choice == com_choice:
            balance += stake * 2
            winning = balance
            second_balance -= stake
            print(f'won: {winning}, you choice: {user_choice} ')
        else:
            balance -= stake
            second_balance += (stake * 2)
    print(balance, second_balance)

flip_da_coin()