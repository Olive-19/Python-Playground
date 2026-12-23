import random
def spin_row():
    symbols = [ "🍉",  "🍓",  "🍋",  "🍒",  "🔔"]
    # results = []
    # for symbol in range(3):
    #     results.append(random.choice)
    # return results
    return [random.choice(symbols) for _ in range(3)]

def display_row(row):
    print("**************")
    print(" | ".join(row))
    print("**************")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if(row[0] == "🍉"):
            return bet * 10
        elif(row[0] == "🍓"):
            return bet * 6
        elif(row[0] == "🍋"):
            return bet * 5
        elif(row[0] == "🍒"):
            return bet * 3
        elif(row[0] == "🔔"):
            return bet * 100
    return 0

def main():
    balance = 100
    print("********************")
    print("<<< SLOT MACHINE >>>")
    print("********************")
    print("\nSymbols:  🍉  🍓  🍋  🍒  🔔")
    while balance>0:
        print(f"Current balance: ₹{balance}")
        try:
            bet = int(input("Place your bet amount: "))
        except ValueError:
            print("Error: Please enter a valid bet amount\n")
            continue
        if bet > balance or bet <= 0:
            print("Error: Please enter a valid bet amount\n")
            continue
        balance -= bet
        row = spin_row()
        print("Spinning...\n")
        display_row(row)
        payout = get_payout(row, bet)
        if payout > 0:
            print(f"You won: ₹{payout}")
            balance += payout
        else:
            print("Sorry you lost this round")
        play_again = input("Do you want to spin again(y/n)?: ").strip().lower()
        if(play_again != 'y'):
            break
    
    print(f"Game Over! Your final balance is ₹{balance}")

if __name__ == "__main__":
    main()