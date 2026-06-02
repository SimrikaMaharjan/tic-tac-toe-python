import tkinter as tk
from tkinter import messagebox
def check_winner():
    for combo in [[0,1,2], [3,4,5], [6,7,8], [0,3,6], [1,4,7], [2,5,8], [0,4,8], [2,4,6]]:
        if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] !="":
            buttons[combo[0]].config(bg = 'green')
            buttons[combo[1]].config(bg = 'green')
            buttons[combo[2]].config(bg = 'green')
            messagebox.showinfo("aalu plus",f"player {buttons[combo[0]]['text']} wins")
            
            winner = True
            return True

    if all(btn["text"] != "" for btn in buttons):
        messagebox.showinfo("aalu plus", "It's a draw!")
        winner = True
        return "draw"

    return False

def button_click(index):
    global current_player, winner
    if buttons[index]["text"] == "" and not winner:
        buttons[index]["text"] = current_player
        result = check_winner()
        if result:
            return
        
        toggle_player()

def toggle_player():
    global current_player
    current_player = 'X' if current_player == "O" else "O"
    label.config(text = f"player {current_player}'s turn")

root = tk.Tk()
root.title("aalu plus")

buttons = [tk.Button(root, text="", font=("normal", 25), width=6, height=2, command=lambda i=i: button_click(i)) for i in range(9)]

for i, button in enumerate(buttons):
    button.grid(row=i//3 , column = i % 3)

current_player = "X"
winner = False
label = tk.Label(root, text = f"player {current_player}'s turn", font=("normal", 15))
label.grid(row=3, column=0, columnspan=3)

root.mainloop()