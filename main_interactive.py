from model import CalculatorModel
from view import CalculatorView
from controller import CalculatorController

def main():
    model = CalculatorModel()
    view = CalculatorView()
    controller = CalculatorController(model, view)

    print("=== Simple MVC Calculator ===")
    print("Available operations: add, sub, mul, div")
    print("Type 'exit' to quit.\n")

    while True:
        operation = input("Enter operation: ").strip().lower()
        if operation == "exit":
            print("Goodbye!")
            break

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            view.show_error("Invalid number. Please try again.")
            continue

        controller.calculate(operation, a, b)

if __name__ == "__main__":
    main()
