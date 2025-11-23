class Calculator:
    def __init__(self):
        pass

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

def main():
    calc = Calculator()
    while True:
        print("\nSelect operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        
        choice = input("Enter choice (1-5): ").strip()
        
        if choice == '5':
            print("Exiting calculator.")
            break
        
        if choice not in ['1', '2', '3', '4']:
            print("Invalid choice. Try again.")
            continue
        
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            
            if choice == '1':
                result = calc.add(a, b)
                print(f"Result: {a} + {b} = {result}")
            elif choice == '2':
                result = calc.subtract(a, b)
                print(f"Result: {a} - {b} = {result}")
            elif choice == '3':
                result = calc.multiply(a, b)
                print(f"Result: {a} * {b} = {result}")
            elif choice == '4':
                result = calc.divide(a, b)
                print(f"Result: {a} / {b} = {result}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
