from tkinter import *
import random

ws = Tk()
ws.title("PythonGuides")
ws.geometry('600x400')
ws.config(bg='#5671A6')

rannum = random.randint(0, 10)
chance = 3

var = IntVar()
disp = StringVar()

def check_guess():
    global rannum
    global chance

    usr_ip = var.get()

    if chance > 0:
        if usr_ip == rannum:
            msg = f'You won! {rannum} is the correct number.'
            disp.set(msg)
        else:
            chance -= 1
            if chance > 0:
                # Provide hint
                if usr_ip < rannum:
                    hint = "Guess a higher number."
                else:
                    hint = "Guess a lower number."
                msg = f'Wrong guess! {chance} chances left. Hint: {hint}'
            else:
                msg = f'Game over! The correct number was {rannum}.'
            disp.set(msg)
    else:
        msg = f'No chances left! The correct number was {rannum}.'
        disp.set(msg)

# UI Components
Label(
    ws,
    text='Number Guessing Game',
    font=('sans-serif', 20),
    relief=SOLID,
    padx=10,
    pady=10,
    bg='#F27D16',
).pack(pady=(10, 0))

Entry(
    ws,
    textvariable=var,
    font=('sans-serif', 18)
).pack(pady=(50, 10))

Button(
    ws,
    text='Submit Guess',
    font=('sans-serif', 18),
    command=check_guess
).pack()

Label(
    ws,
    textvariable=disp,
    bg='#5671A6',
    font=('sans-serif', 14)
).pack(pady=(20, 0))

ws.mainloop()

