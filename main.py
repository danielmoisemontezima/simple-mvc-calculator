from model import CalculatorModel
from view import CalculatorView
from controller import CalculatorController

def main():
    model = CalculatorModel()
    view = CalculatorView()
    controller = CalculatorController(model, view)

    # Example usage
    controller.calculate("add", 5, 3)
    controller.calculate("sub", 10, 4)
    controller.calculate("mul", 6, 7)
    controller.calculate("div", 20, 5)
    controller.calculate("div", 10, 0)  # triggers error

if __name__ == "__main__":
    main()
