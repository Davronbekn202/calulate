while True:
    digit1 = int(input("enter fist number: "))
    operator = input("Enter the operator: ")
    digit2 = int(input("enter fist number: "))
    def hisobla(x,y):
        if operator == "*":
            return f" {x} * {y} = {x * y}"
        elif operator == "+":
            return f" {x} + {y} = {x + y}"
        elif operator == "-":
            return f" {x} - {y} = {x - y}"
        elif operator == "/":
            return f" {x} / {y} = {x // y}"
        try:
            valid = "* / - +".split()
            if operator not in valid:
                raise ValueError("invalid operator, allowed(*, /, -, +,)")
            else:
                pass
        except Exception as error:
            return error
    show = hisobla(digit1,digit2)
    print(show)
