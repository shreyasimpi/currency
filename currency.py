
def inr_to_usd(rupees):
    return rupees / 98


def usd_to_inr(dollars):
    return dollars * 98


if __name__ == "__main__":
    print("1. INR to USD")
    print("2. USD to INR")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        rupees = float(input("Enter amount in INR: "))
        print("Amount in USD:", round(inr_to_usd(rupees), 2))

    elif choice == 2:
        dollars = float(input("Enter amount in USD: "))
        print("Amount in INR: Rs.", usd_to_inr(dollars))

    else:
        print("Invalid choice")
