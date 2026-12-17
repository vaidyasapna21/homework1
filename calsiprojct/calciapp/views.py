
from django.shortcuts import render


def calculator(request):
    result = None
    error = None
    num1 = ""
    num2 = ""
    operator = "+"

    if request.method == "POST":
        num1 = request.POST.get("num1", "").strip()
        num2 = request.POST.get("num2", "").strip()
        operator = request.POST.get("operator", "+")

        try:
            a = float(num1)
            b = float(num2)

            if operator == "+":
                result = a + b

            elif operator == "-":
                result = a - b

            elif operator == "*":
                result = a * b

            elif operator == "/":
                if b == 0:
                    error = "Cannot divide by zero!"
                else:
                    result = a / b

            elif operator == "%":
                if b == 0:
                    error = "Cannot divide by zero!"
                else:
                    result = a % b

            else:
                error = "Invalid operator!"

        except ValueError:
            error = "Please enter valid numbers."
        except ZeroDivisionError:
            error = "Cannot divide by zero!"

    return render(request, "calci.html", {
        "result": result,
        "error": error,
        "num1": num1,
        "num2": num2,
        "operator": operator,
    })
