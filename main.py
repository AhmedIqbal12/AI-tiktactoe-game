import tkinter as tk
from tkinter import messagebox
import copy

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe - AI Powered")
        self.root.resizable(False, False)
        
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'  # Human is X, AI is O
        self.game_over = False
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        
        # Create UI
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title = tk.Label(self.root, text="Tic Tac Toe", font=('Arial', 24, 'bold'), pady=10)
        title.grid(row=0, column=0, columnspan=3)
        
        # Info label
        self.info_label = tk.Label(self.root, text="You are X - Make your move!", 
                                    font=('Arial', 12), pady=5)
        self.info_label.grid(row=1, column=0, columnspan=3)
        
        # Game board
        frame = tk.Frame(self.root, bg='#2c3e50')
        frame.grid(row=2, column=0, columnspan=3, padx=10, pady=10)
        
        for i in range(3):
            for j in range(3):
                btn = tk.Button(frame, text='', font=('Arial', 32, 'bold'),
                               width=5, height=2, bg='#ecf0f1',
                               command=lambda r=i, c=j: self.make_move(r, c))
                btn.grid(row=i, column=j, padx=2, pady=2)
                self.buttons[i][j] = btn
        
        # Reset button
        reset_btn = tk.Button(self.root, text="New Game", font=('Arial', 14),
                             command=self.reset_game, bg='#3498db', fg='white',
                             padx=20, pady=5)
        reset_btn.grid(row=3, column=0, columnspan=3, pady=10)
        
    def make_move(self, row, col):
        if self.game_over or self.board[row][col] != '' or self.current_player == 'O':
            return
        
        # Human move
        self.board[row][col] = 'X'
        self.buttons[row][col].config(text='X', fg='#3498db', state='disabled')
        
        if self.check_winner('X'):
            self.end_game("Congratulations! You won!")
            return
        
        if self.is_board_full():
            self.end_game("It's a draw!")
            return
        
        # AI move
        self.current_player = 'O'
        self.info_label.config(text="AI is thinking...")
        self.root.update()
        
        ai_row, ai_col = self.get_best_move()
        self.board[ai_row][ai_col] = 'O'
        self.buttons[ai_row][ai_col].config(text='O', fg='#e74c3c', state='disabled')
        
        if self.check_winner('O'):
            self.end_game("AI wins! Better luck next time.")
            return
        
        if self.is_board_full():
            self.end_game("It's a draw!")
            return
        
        self.current_player = 'X'
        self.info_label.config(text="Your turn!")
        
    def get_best_move(self):
        best_score = float('-inf')
        best_move = None
        
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == '':
                    self.board[i][j] = 'O'
                    score = self.minimax(self.board, 0, False)
                    self.board[i][j] = ''
                    
                    if score > best_score:
                        best_score = score
                        best_move = (i, j)
        
        return best_move
    
    def minimax(self, board, depth, is_maximizing):
        # Check terminal states
        if self.check_winner('O'):
            return 10 - depth
        if self.check_winner('X'):
            return depth - 10
        if self.is_board_full():
            return 0
        
        if is_maximizing:
            best_score = float('-inf')
            for i in range(3):
                for j in range(3):
                    if board[i][j] == '':
                        board[i][j] = 'O'
                        score = self.minimax(board, depth + 1, False)
                        board[i][j] = ''
                        best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for i in range(3):
                for j in range(3):
                    if board[i][j] == '':
                        board[i][j] = 'X'
                        score = self.minimax(board, depth + 1, True)
                        board[i][j] = ''
                        best_score = min(score, best_score)
            return best_score
    
    def check_winner(self, player):
        # Check rows
        for row in self.board:
            if all(cell == player for cell in row):
                return True
        
        # Check columns
        for col in range(3):
            if all(self.board[row][col] == player for row in range(3)):
                return True
        
        # Check diagonals
        if all(self.board[i][i] == player for i in range(3)):
            return True
        if all(self.board[i][2-i] == player for i in range(3)):
            return True
        
        return False
    
    def is_board_full(self):
        return all(cell != '' for row in self.board for cell in row)
    
    def end_game(self, message):
        self.game_over = True
        self.info_label.config(text=message)
        messagebox.showinfo("Game Over", message)
    
    def reset_game(self):
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.game_over = False
        self.info_label.config(text="You are X - Make your move!")
        
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(text='', state='normal', bg='#ecf0f1')

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()