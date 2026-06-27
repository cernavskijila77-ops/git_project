print("Калькулятор!")
history = []

def plus(a,b):
    return a + b

def minus(a,b):
    return a - b

def mnoj(a,b):
    return a * b

def dil(a,b):
    if b == 0:
        return "На нуль ділити не можна!"
    else:
        return a / b
    
    
while True:
    diya = input("Введіть операцію (+, -, *, /): ")
    if diya not in ["+", "-", "*", "/"]:
        print("Невірна операція")
        continue


    try:
        num = int(input("Введіть перше число: "))
        num2 = int(input("Введіть друге число: "))
    except ValueError:
        print("Потрібно вводити число!")
        continue
    
    if diya == "+":
        result = plus(num, num2)
        
    elif diya == "-":
        result = minus(num, num2)
        
    elif diya == "*":
        result = mnoj(num, num2)

    elif diya == "/":
        result = dil(num, num2)
    print("Результат:", result)

    history.append(result)

    stop = input("Показати історію операцій? (так/ні): ") .lower()
    if stop == "ні":
        print("Програму завершенно")
        break
    else:
        print(history)
        
    

