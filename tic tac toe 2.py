import tkinter as tk
from tkinter import messagebox
# Constants
WIDTH = 300
HEIGHT = 300
PADDING = 10
FONT = ('Arial', 100)

class TicTacToe:
    def __init__(self, master):
        self.master = master
        self.master.title('Tic Tac Toe')
        self.master.geometry(f'{WIDTH}x{HEIGHT}')

        # Initialize game variables
        self.current_player = 'X'
        self.board = [['', '', ''], ['', '', ''], ['', '', '']]

        # Create buttons
        self.buttons = [[None]*3 for _ in range(3)]
        for row in range(3):
            for col in range(3):
                button = tk.Button(self.master, width=3, height=1, font=FONT,
                                   command=lambda row=row, col=col: self.on_button_click(row, col))
                button.grid(row=row, column=col, padx=PADDING, pady=PADDING)
                self.buttons[row][col] = button

        # Create status label
        self.status_label = tk.Label(self.master, text=f"{self.current_player}'s turn", font=('Arial', 20))
        self.status_label.grid(row=3, column=0, columnspan=3)

    def on_button_click(self, row, col):
        if self.board[row][col] == '':
            # Update board and button
            self.board[row][col] = self.current_player
            self.buttons[row][col].configure(text=self.current_player)

            # Check for win/draw
            if self.check_for_win() or self.check_for_draw():
                self.disable_buttons()

            # Switch players
            self.current_player = 'O' if self.current_player == 'X' else 'X'
            self.status_label.configure(text=f"{self.current_player}'s turn")

    def check_for_win(self):
        for i in range(3):
            # Check row
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != '':
                self.status_label.configure(text=f"{self.current_player} wins!")
                return True
            # Check column
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != '':
                self.status_label.configure(text=f"{self.current_player} wins!")
                return True
        # Check diagonal
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != '' or \
           self.board[0][2] == self.board[1][1] == self.board[2][0] != '':
            self.status_label.configure(text=f"{self.current_player} wins!")
            return True
        return False

    def check_for_draw(self):
        for row in self.board:
            if '' in row:
                return False
        self.status_label.configure(text="It's a draw!")
        return True

    def disable_buttons(self):
        for row in self.buttons:
            for button in row:
                button.configure(state=tk.DISABLED)


if __name__ == '__main__':
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
