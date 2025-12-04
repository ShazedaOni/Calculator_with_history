import os
History_file = 'history.txt'

def show_history():
    if not os.path.exists(History_file):
        open(History_file, "w").close()

    with open(History_file, "r") as file:
        lines = file.readlines()

    if len(lines) == 0:
        print("No history found!")
    else:
        for line in reversed(lines):
            print(line.strip())

def clear_history():
    with open(History_file, 'w'):
        pass
    print('History cleared.')

def save_history(equation, result):
    with open(History_file, 'a') as file:
        file.write(equation + " = " + str(result) + "\n")

def calculate(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print("Invalid Input. Use format: number operator number (e.g. 8 + 8)")
        return

    num1 = float(parts[0])
    op = parts[1]
    num2 = float(parts[2])

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print("Cannot divide by zero.")
            return
        result = num1 / num2
    else:
        print("Invalid Operator. Use only + - * /")
        return

    if result == int(result):
        result = int(result)

    print("Result:", result)
    save_history(user_input, result)

def main():
    print('__Simple calculator (type history, clear or exit)__')
    while True:
        user_input = input("Enter calculation or command: ")
        if user_input == 'exit':
            print("Goodbye")
            break
        elif user_input == 'history':
            show_history()
        elif user_input == 'clear':
            clear_history()
        else:
            calculate(user_input)

main()
