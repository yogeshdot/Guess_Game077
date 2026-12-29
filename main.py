import random

def guess(x):
    random_number=random.randint(1,x)
    guess=0
    while guess!=random_number:
        guess=int(input(f'Guess a number between 1 to {x}: '))

        if guess>random_number:
            print('Sorry its too high')
        elif guess<random_number:
            print('Sorry its too small')
    print(f'Yay You Won you guessed correct number {random_number}')


#guess(10)

def computer_guess(x):
    low=1
    high=x
    feedback=''
    while feedback!='c':
        if low!=high:
            guess=random.randint(low,high)
        else:
            guess=high

        feedback=input(f'Is {guess} too high (H), too low (L), or correct (C)???').lower()
        if feedback=='h':
            high=guess-1
        elif feedback=='l':
            low=guess+1
    print(f'Yay the computer guessed your number {guess} correctly!')

computer_guess(1000)

        