import tkinter
from tkinter import *

def onclick(row, col):
    if Board[row][col]["text"] != "":
        return False
    Board[row][col]["text"] = "x"

window = Tk()
# window.geometry("100x100")
window.title("Tic Tac Toe!")

Board = []
for i in range(3):
    row=[]
    for j in range(3):
        btn = Button(window, bg = "Orange", font = ("Aptos", 75,"bold"), width=5, height=3, command=lambda row = i, column = j:onclick(row,column))
        btn.grid(row=i, column=j)
        row.append(btn)
    Board.append(row)
    
window.mainloop()