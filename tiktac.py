import tkinter as tk
from tkinter import messagebox

def kazanan_kontrol(): #kazanan olup olmadığını kontrol eder
    global winner
    for combo in [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]:
        if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] != "":
            buttons[combo[0]].config(bg="yellow")
            buttons[combo[1]].config(bg="yellow")
            buttons[combo[2]].config(bg="yellow")
            messagebox.showinfo("tictactoe", f"Player {buttons[combo[0]]['text']} kazandı!")
            winner = True
            root.quit()

def button_click(index): #butona tıklandığında çağrılan fonksiyon
    global winner
    if buttons[index]["text"] == "" and not winner:
        buttons[index]["text"] = oyuncu_sirasi
        kazanan_kontrol()
        if not winner:  # Eğer kazanan yoksa oyuncu değiştir
            oyuncu_değiş()

def oyuncu_değiş():
    global oyuncu_sirasi
    oyuncu_sirasi = "X" if oyuncu_sirasi == "O" else "O"
    label.config(text=f"Player {oyuncu_sirasi}'s turn")

root = tk.Tk()
root.title("tictactoe")

buttons = [tk.Button(root, text="", font=("normal", 25), width=6, height=2,
command=lambda i=i: button_click(i)) for i in range(9)]

for i, button in enumerate(buttons):
    button.grid(row=i // 3, column=i % 3)

oyuncu_sirasi = "X"
winner = False
label = tk.Label(root, text=f"Player {oyuncu_sirasi}'s turn", font=("normal", 16))
label.grid(row=3, column=0, columnspan=3)

root.mainloop()