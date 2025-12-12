import random

#options =("rock", "paper", "scissors")
#player = None
#computer = random.choice(options)
#while player not in options:
 #   player = input("enter a choice (rock, paper, scissors):")
#print(f"player: {player}")
#print(f"computer: {computer}")

#if player == computer:
 #   print("its a tie")
  #  print("enter again")
#elif player == "rock" and computer == "scissors":
 #   print("you win")
#elif player ==  "paper" and computer == "rock:":
 #   print("you win")
#elif player == "scisors" and computer == "paper":
 #  print("you win")
#else:
 #   print("you loose")

 #dice roller program

#def shipping_label(*args, **kwargs):
 #   for arg in args:
  #      print(arg, end=" ")
   # print()
#    if "apt" in kwargs:
 #       print(f"{kwargs.get('street')} {kwargs.get("apt")}")
  #  elif "pobox" in kwargs:
   #     print(f"{kwargs.get('street')}")
    #    print(f"{kwargs.get("pobox")}")
    #else:
     #    print(f"{kwargs.get('street')}")

    #print(f"{kwargs.get("city")}, {kwargs.get("state")}, {kwargs.get("zip"),}" )

#shipping_label("Dr," "spongbob", "squarepants", "III",
 #              street="123 fake st",
  #             apt="100",
   #            city="detroit",
    #           state="HI",
     #          zip="54321")

#  python banking progress


def show_balance(balance):
    print("")
    print(f"show balance ${balance:.2f}")
    print("")

def deposit():
    amount = float(input(f"enter amount to be deposited: "))
    if amount < 0:
        print("that is not a valid amount")
        return 0
    else:
        return amount

def withdrawal(withdraw):
    withdraw = float(input("enter amount to be withrawn: "))
    if withdraw > balance:
        print("insufficient funds")
        return 0
    else:
        return withdraw
    print("transaction successful")

balance = 0
is_running = True

while is_running:
    print("banking in progress")
    print("1. show balance")
    print("2. deposit")
    print("3. withdrawal")
    print("4. quit")
    choice = input("Enter your choice: ")
    if choice =="1":
        show_balance()
    elif choice =="2":
       balance += deposit()

    elif choice =="3":
         withdrawal()

    elif choice =="4":
         is_running = False
    else:

         print("that is not a valid choice")
print("transaction successful")
