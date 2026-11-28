
def inr_to_usd(rupees):
    return rupees / 98


if __name__ == "__main__":
    rupees = float(input("Enter amount in INR: "))
    dollars = inr_to_usd(rupees)

    print("Amount in INR: Rs.", rupees)
    print("Amount in USD: $", round(dollars, 2))
