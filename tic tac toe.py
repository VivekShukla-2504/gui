import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self):
        self.player = "X"
        self.board = [" "]*9

        self.root = tk.Tk()
        self.root.title("Tic Tac Toe")

        self.buttons = []
        for i in range(3):
            row = []
            for j in range(3):
                button = tk.Button(self.root, text="", width=10, height=5, font=("Arial", 20))
                button.grid(row=i, column=j)
                button.config(command=lambda button=button: self.click(button))
                row.append(button)
            self.buttons.append(row)

    def click(self, button):
        row, col = self.get_index(button)
        if self.board[row*3+col] == " ":
            button.config(text=self.player)
            self.board[row*3+col] = self.player
            if self.check_winner():
                messagebox.showinfo("Game Over", f"{self.player} wins!")
                self.root.destroy()
            elif " " not in self.board:
                messagebox.showinfo("Game Over", "Tie game!")
                self.root.destroy()
            else:
                self.switch_player()

    def switch_player(self):
        if self.player == "X":
            self.player = "O"
        else:
            self.player = "X"

    def get_index(self, button):
        for i in range(3):
            for j in range(3):
                if self.buttons[i][j] == button:
                    return i, j

    def check_winner(self):
        for i in range(3):
            if self.board[i*3] == self.board[i*3+1] == self.board[i*3+2] != " ":
                return True
            if self.board[i] == self.board[i+3] == self.board[i+6] != " ":
                return True
        if self.board[0] == self.board[4] == self.board[8] != " ":
            return True
        if self.board[2] == self.board[4] == self.board[6] != " ":
            return True
        return False

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    game = TicTacToe()
    game.run()




