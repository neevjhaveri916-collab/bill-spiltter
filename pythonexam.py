while True:
    print("\n===== Restaurant Bill Split Calculator =====")

    # Number of people validation
    while True:
        people = int(input("Enter number of people: "))
        if people > 0:
            break
        else:
            print("Error! Number of people must be greater than 0.")

    # Bill amount
    bill = float(input("Enter total bill amount: "))

    # Tip percentage
    tip_percent = int(input("Enter tip percentage (0, 5, 10, 15, 20): "))

    # Validation
    if bill < 0 or tip_percent < 0:
        print("Error! Bill amount and tip percentage cannot be negative.")
    else:
        # Calculations
        tip = (tip_percent / 100) * bill
        final_bill = bill + tip
        per_person = final_bill / people

        # Output
        print("\n------ Bill Summary ------")
        print(f"Bill Amount      : ₹{bill:.2f}")
        print(f"Tip Percentage   : {tip_percent}%")
        print(f"Tip Amount       : ₹{tip:.2f}")
        print(f"Final Bill       : ₹{final_bill:.2f}")
        print(f"Per Person Share : ₹{per_person:.2f}")

    # Repeat
    choice = input("\nDo you want to calculate another bill? (y/n): ")

    if choice.lower() != 'y':
        print("Thank you for using the Restaurant Bill Split Calculator!")
        break