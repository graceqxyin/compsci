import random
import DieandDice as d


def roll_die(some_die):

        some_die.roll()
        print(f'\nCurrent Roll:')
        print(some_die)

        
def check_result(user_guess, first_die, second_die):        

        if (user_guess == 'higher' and second_die > first_die) or \
           (user_guess == 'lower' and second_die < first_die):
            return second_die.value()
        
        else:
            return 0


def high_low_game():

    score = 0
    first_die = d.Die(6)
    second_die = d.Die(6)
    
    play_again = 'yes'
    while play_again == 'yes':
        print("\n--- New Round ---")

        roll_die(first_die)
        user_guess = input("Will the next roll be 'higher' or 'lower'? ").lower()
        roll_die(second_die)

        round_score = check_result(user_guess, first_die, second_die)
        score += round_score
        print(f'\nYour new score is {score}')
        
        play_again = input("Do you want to play another round? (yes/no): ").lower()
        


high_low_game()
