import tkinter as tk

calculation = "" 

def add_to_display(symbol):
    global calculation
    calculation += str(symbol)
    display.delete(1.0, "end")
    display.insert(1.0, calculation)

def evaluate_calculation():
    global calculation
    try:
        calculation = str(eval(calculation))
        display.delete(1.0, "end")
        display.insert(1.0, calculation)
    except:
        clear_display()
        display.insert(1.0, "Error")

def clear_display():
    global calculation
    calculation = ""
    display.delete(1.0, "end")

# GUI =======================
root = tk.Tk()
root.geometry("300x275")

# Display
display = tk.Text(root, height=2, width=16, font=("Arial",24))
display.grid(columnspan=5)

# Buttons
btn_1 = tk.Button(root, text="1", command=lambda: add_to_display(1), width=5, font=("Arial",14))
btn_1.grid(row=2, column=1)

btn_2 = tk.Button(root, text="2", command=lambda: add_to_display(2), width=5, font=("Arial",14))
btn_2.grid(row=2, column=2)

btn_3 = tk.Button(root, text="3", command=lambda: add_to_display(3), width=5, font=("Arial",14))
btn_3.grid(row=2, column=3)

btn_4 = tk.Button(root, text="4", command=lambda: add_to_display(4), width=5, font=("Arial",14))
btn_4.grid(row=3, column=1)

btn_5 = tk.Button(root, text="5", command=lambda: add_to_display(5), width=5, font=("Arial",14))
btn_5.grid(row=3, column=2)

btn_6 = tk.Button(root, text="6", command=lambda: add_to_display(6), width=5, font=("Arial",14))
btn_6.grid(row=3, column=3)

btn_7 = tk.Button(root, text="7", command=lambda: add_to_display(7), width=5, font=("Arial",14))
btn_7.grid(row=4, column=1)

btn_8 = tk.Button(root, text="8", command=lambda: add_to_display(8), width=5, font=("Arial",14))
btn_8.grid(row=4, column=2)

btn_9 = tk.Button(root, text="9", command=lambda: add_to_display(9), width=5, font=("Arial",14))
btn_9.grid(row=4, column=3)

btn_0 = tk.Button(root, text="0", command=lambda: add_to_display(0), width=5, font=("Arial",14))
btn_0.grid(row=5, column=1)

btn_plus = tk.Button(root, text="+", command=lambda: add_to_display("+"), width=5, font=("Arial",14))
btn_plus.grid(row=2, column=4)

btn_minus = tk.Button(root, text="-", command=lambda: add_to_display("-"), width=5, font=("Arial",14))
btn_minus.grid(row=3, column=4)

btn_mult = tk.Button(root, text="*", command=lambda: add_to_display("*"), width=5, font=("Arial",14))
btn_mult.grid(row=4, column=4)

btn_div = tk.Button(root, text="/", command=lambda: add_to_display("/"), width=5, font=("Arial",14))
btn_div.grid(row=5, column=4)

btn_lparen = tk.Button(root, text="(", command=lambda: add_to_display("("), width=5, font=("Arial",14))
btn_lparen.grid(row=5, column=2)

btn_rparen = tk.Button(root, text=")", command=lambda: add_to_display(")"), width=5, font=("Arial",14))
btn_rparen.grid(row=5, column=3)

btn_clear = tk.Button(root, text="C", command=clear_display, width=11, font=("Arial",14))
btn_clear.grid(row=6, column=1, columnspan=2)

btn_equal = tk.Button(root, text="=", command=evaluate_calculation, width=11, font=("Arial",14))
btn_equal.grid(row=6, column=3, columnspan=2)

root.mainloop()