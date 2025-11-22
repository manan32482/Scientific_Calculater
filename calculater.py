import tkinter as tk
import math

expression = ""

def press(num):
    global expression
    expression = expression + str(num)
    equation.set(expression)

def equalto():
    try:
        global expression
        result = str(eval(expression))
        equation.set(result)
        expression = ""
    except:
        equation.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("")

def scientific_func(func):
    global expression
    try:
        value = float(expression)
        if func == "sqrt":
            expression = str(math.sqrt(value))
        elif func == "sin":
            expression = str(math.sin(math.radians(value)))
        elif func == "cos":
            expression = str(math.cos(math.radians(value)))
        elif func == "tan":
            expression = str(math.tan(math.radians(value)))
        elif func == "log":
            expression = str(math.log10(value))
        equation.set(expression)
        expression = ""
    except:
        equation.set("Error")
        expression = ""

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("350x500")

equation = tk.StringVar()

input_field = tk.Entry(root, textvariable=equation, font=("Arial", 20), bd=10, justify="right")
input_field.grid(columnspan=4, ipadx=10, ipady=15)

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("+", 4, 2), ("=", 4, 3)
]

for (text, row, col) in buttons:
    tk.Button(root, text=text, width=7, height=3,
              command=lambda t=text: press(t) if t != "=" else equalto()).grid(row=row, column=col)

# Scientific Buttons
sci_buttons = [
    ("sin", 5, 0), ("cos", 5, 1), ("tan", 5, 2),
    ("sqrt", 6, 0), ("log", 6, 1), ("C", 6, 2)
]

for (text, row, col) in sci_buttons:
    tk.Button(root, text=text, width=7, height=3,
              command=lambda t=text: scientific_func(t) if t != "C" else clear()).grid(row=row, column=col)

root.mainloop()