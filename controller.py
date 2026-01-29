class CalculatorController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def calculate(self, operation, a, b):
        try:
            if operation == "add":
                result = self.model.add(a, b)
            elif operation == "sub":
                result = self.model.subtract(a, b)
            elif operation == "mul":
                result = self.model.multiply(a, b)
            elif operation == "div":
                result = self.model.divide(a, b)
            else:
                raise ValueError("Unknown operation")

            self.view.show_result(result)

        except Exception as err:
            self.view.show_error(str(err))
