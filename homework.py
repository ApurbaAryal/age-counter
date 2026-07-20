age = input("Enter your age: ")

try:
    age = int(age)

    if age == 0:
        print("0 is not an valid number!")
    else:
        if age % 2 == 0:
            print("Age is Even")
        else:
            print("Age is Odd")

except:
    print("Value Error! Please enter a whole number.")
