correct_pin = "1234"
attempts = 3

while attempts > 0:
    pin = input("Enter your 4-digit PIN: ")
    if not pin.isdigit() or len(pin) != 4:
        print("Invalid PIN format. Please enter a 4-digit number.\n")
        continue 

    if pin == correct_pin:
        print("Access Granted. Welcome!")
        break  
    else:
        attempts -= 1
        print(f"Incorrect PIN. You have {attempts} attempt(s) left.\n")

else:
    print("Access Denied. Too many incorrect attempts.")
