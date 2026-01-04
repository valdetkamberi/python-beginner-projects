    def add(a ,b):
        return a + b
    def subtract(a, b):
        return a - b
    def multiply(a, b):
        return a * b
    def divide(a, b):
        if b == 0:
            return None
        else:
            return a /b
        
    def get_numbers():
        while True:
            try:
                num1 = int(input("Enter your first number: "))
                num2 = int(input("Enter your second number: "))
                return num1,num2
            except ValueError:
                # Use except so the program doesnt crash on Invalid input
                print("Enter a number")
            
            
    def main_menu():
        print("\n1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

    def calculator():
        while True:
            main_menu()
            choice = input("Choose an option: ").strip()

            if choice == "5":
                print("Goodbye")
                break
                # Prevent invalid menu choices from breaking program flow
            elif choice not in {"1","2","3","4","5"}:
                print("Choose a valid option")
                continue
                
            num1,num2 = get_numbers()

            if choice == "1":
                result = add(num1,num2)
            elif choice =="2":
                result = subtract(num1,num2)
            elif choice == "3":
                result = multiply(num1,num2)
            elif choice == "4":
                result = divide(num1,num2)
                if result is None:
                    print("Cannot divide with 0")
                    continue
        
            print(f"Result is {result}")

    calculator()