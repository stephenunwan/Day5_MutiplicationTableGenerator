
print("Welcome to your multiplication table generator.")

start = True
while start:
    try:
        number_choice = int(input("Input a number: "))
        number_choice_range = int(input("Input number choice range: "))

        if number_choice == 0 or number_choice_range == 0:
            print("Invalid input. Please choose a number that is not zero.")
            continue
        
        print(f"Showing from (1 X 1) to ({number_choice} X {number_choice_range})")
        width = len(str(number_choice * number_choice)) + 8
        for i in range (1, number_choice + 1):
            for n in range (1, number_choice_range + 1):
                print(f"{i} x {n} = {i*n:^{width}}", end = "")
            print("\n")

    except ValueError:
        print("Invalid input. Please choose a number.")
        continue

    while True:
        generate_again = input("Do you want to generate another multiplication table? yes/no: ").strip().lower()
        if generate_again == "yes":
            print("ALRIGHT!")  
            break

        elif generate_again == "no":
            print("BYE!")
            start = False
            break

        else:
            print("Please choose yes or no")



