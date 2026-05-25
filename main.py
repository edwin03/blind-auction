import os
from art import logo

def check_highest_bidder(bidders):
    max_key = max(bidders, key=bidders.get)
    print(f"{max_key} wins! With a bid of ${bidders[max_key]}.")

def clear_screen():
    if os.system == "nt":
        os.system('cls') # This for windows os
    else:
        os.system('clear')
    print("")

print(logo)

game_on = True
bidders = {}

while game_on:
    name = input("What is your name? \n")
    bid = int(input("What is your bid? $"))
    bidders[name] = bid
    cont = input("Are there more bidders? Type 'yes' or 'no'.\n").lower()
    if cont == "no":
        game_on = False
        check_highest_bidder(bidders)
    else:
        clear_screen()