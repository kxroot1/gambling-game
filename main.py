import random as r

balance = 100
symbols = ["🍋","🍇","🍎","🍄","🥒"]



def play():
    global balance

    print("syboles li kaynin: 🍋🍇🍎🍄🥒")

    while True:
        x = input("ktb spin bach tol3b wla q bach tkhrj: ")

        if x.upper() == "Q":
            break

        elif x.upper() == "SPIN":
            if balance < 2:
                print("ma3ndkch flos bach tl3ab")
                break

            balance -= 2
            print("mchat lik 2$")

            symbole1 = r.choices(symbols, weights=[30, 25, 20, 10, 15], k=1)[0]
            symbole2 = r.choices(symbols, weights=[30, 25, 20, 10, 15], k=1)[0]
            symbole3 = r.choices(symbols, weights=[30, 25, 20, 10, 15], k=1)[0]

            print(f"| {symbole1} | {symbole2} | {symbole3} |")

            if symbole1 == symbole2 == symbole3:
                print("====================")
                print("JACKPOT! 3 b7al b7al")

                if symbole1 == "🍄":
                    win = 25
                elif symbole1 == "🍎":
                    win = 15
                elif symbole1 == "🍇":
                    win = 12
                elif symbole1 == "🍋":
                    win = 10
                else:  # 🥒
                    win = 8

                balance += win
                print(f"rb7ti {win}$")
                print(f"dariba:{win/10}")
                balance -= win/10
                print("====================")

            elif symbole1 == symbole2 or symbole1 == symbole3 or symbole2 == symbole3:
                win = 4
                balance += win
                print("====================")
                print(f"jawk juj b7al b7al, rb7ti {win}$")
                print("====================")

            else:
                print("====================")
                print("ma rb7ti walo")
                print("====================")

            print(f"balance dyalk daba: ${balance:.2f}")

        else:
            print("dkhlti ghalat")




def about():
    print("======================================")
    print(
        "hadi game dyal l9mr, katbda b 100$.\n"
        "fkola mra katdir SPIN, kaytn9s lik 2$.\n"
        "ila jawo juj symbols b7al b7al, katrb7 4$.\n"
        "ila jawo 3 symbols b7al b7al, katrb7 jackpot 7sab symbol:\n"
        "🍄 = 25$\n"
        "🍎 = 15$\n"
        "🍇 = 12$\n"
        "🍋 = 10$\n"
        "🥒 = 8$\n"
        "o kanakhdo dariba\n"
        "rah symbols ma kaykhrjosh b nafs nissba, kaynin wahdin kaybano kter mn wahdin.\n"
        "ila wsal balance dyalk l 9l mn 2$, ma t9drch tzid tl3ab."
    )
    print("======================================")
    
    

def show_balance():
    print("====================")
    print(f"your balance: ${balance:.2f}")
    print("====================")



def main():
    while True:
        print("====================")
        print("Welcome to the 9MR Game!")
        print("====================")
        print("1.play")
        print("2.show balance")
        print("3.about")
        print("4.exit")

        try:
            choice = int(input("entree your choice: "))
                
            if choice == 1:
                play()

            elif choice == 2:
                show_balance()

            elif choice == 3:
                about()

            elif choice == 4:

                
                break
            else:
                print("hadchi li dkhlti ghalat!")
        except ValueError:
            print("dkhl ra9m s7i7")



if __name__ == "__main__":
    main()
