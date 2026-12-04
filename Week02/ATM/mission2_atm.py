balance = 25000
correct_pin = "1234"
max_attempts = 3
attempts = 0
authenticated = False

# 1. PIN check (maximum 3 attempts)
while attempts < max_attempts:
    pin = input("PIN din: ")
    if pin == correct_pin:
        authenticated = True
        print("PIN sothik hoyeche!")
        break
    else:
        attempts += 1
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"Bhul PIN! Aro {remaining} bar sujog baki ache.")
        else:
            print("Apnar card atke geche")

# 2. Withdrawal and transaction loop after valid PIN
if authenticated:
    while True:
        print(f"\nBartoman balance: ৳{balance:,}")

        while True:
            amount = int(input("Koto taka tulte chan? (Cancel korte 0 likhun): "))

            if amount == 0:
                print("Lenden cancel kora hoyeche.")
                amount = None
                break
            elif amount < 0:
                print("Negative poriman grohonjoggo noy. Abar chesta korun.")
            elif amount % 500 != 0:
                print("৳500-er gunitok din")
            elif amount > 20000:
                print("Ekbare sorbochcho ৳20,000")
            elif amount > balance:
                print("Balance jotheshto nei.")
            else:
                break

        # Note calculation and receipt
        if amount is not None:
            notes_1000 = amount // 1000
            remaining_after_1000 = amount % 1000
            notes_500 = remaining_after_1000 // 500

            balance -= amount

            print("\n--- ATM Receipt ---")
            print(f"Uttolito taka: ৳{amount:,}")
            print(f"৳1000 note: {notes_1000}ta")
            print(f"৳500 note: {notes_500}ta")
            print(f"Baki balance: ৳{balance:,}")
            print("-------------------")

        # Bonus: another transaction?
        choice = input("\nArekta lenden korben? (y/n): ")
        if choice != "y" and choice != "Y":
            print("Dhonnobad! Amader ATM bebohar korar jonno.")
            break