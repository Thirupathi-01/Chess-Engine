import tkinter as tk
from tkinter import Canvas, messagebox
import os
from pathlib import Path
from .board import Board
from .moves import MoveValidator
from .move_generator import MoveGenerator
from .opponent import Opponent

class ChessGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Chess Engine")
        self.root.geometry("500x500")
        self.root.configure(bg="#333333")
        
        self.board = Board()
        self.square_size = 60
        self.board_size = 8 * self.square_size
        self.move_validator = MoveValidator(self.board)
        self.move_generator = MoveGenerator(self.board)
        self.opponent = Opponent(self.board)
        
        # Create main frame
        self.main_frame = tk.Frame(root, bg="#333333")
        self.main_frame.pack(pady=10)
        
        # Create canvas for drawing board
        self.canvas = Canvas(
            self.main_frame,
            width=self.board_size,
            height=self.board_size,
            bg="#8B7355",
            highlightthickness=0
        )
        self.canvas.pack()
        
        # Bind mouse events
        self.canvas.bind("<Button-1>", self.on_square_click)
        
        # Piece images cache
        self.piece_images = {}
        self.selected_piece = None
        self.selected_square = None
        self.current_turn = "white"  # Track whose turn it is
        self.available_moves = []  # Store available moves for selected piece
        
        # Load pieces
        self.load_piece_images()
        
        # Draw initial board
        self.draw_board()
        
    def load_piece_images(self):
        """Load piece images from files or create simple text representations"""
        # Piece mapping
        pieces = {
            'WP': '♙', 'WN': '♘', 'WB': '♗', 'WR': '♖', 'WQ': '♕', 'WK': '♔',
            'BP': '♟', 'BN': '♞', 'BB': '♝', 'BR': '♜', 'BQ': '♛', 'BK': '♚'
        }
        self.piece_symbols = pieces
        
    def draw_board(self):
        """Draw the chess board with squares and pieces"""
        self.canvas.delete("all")
        
        # Draw squares
        for rank in range(8):
            for file in range(8):
                x1 = file * self.square_size
                y1 = rank * self.square_size
                x2 = x1 + self.square_size
                y2 = y1 + self.square_size
                
                # Alternate square colors
                color = "#F0D9B5" if (rank + file) % 2 == 0 else "#B58863"
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline=color)
                
                # Draw piece if exists (remember board is stored rank 0-7 from bottom to top)
                piece = self.board.get_piece(7 - rank, file)
                if piece:
                    self.draw_piece(file, rank, piece)
    
    def draw_piece(self, file, rank, piece):
        """Draw a piece on the board"""
        if piece not in self.piece_symbols:
            return
            
        x = file * self.square_size + self.square_size // 2
        y = rank * self.square_size + self.square_size // 2
        
        symbol = self.piece_symbols[piece]
        color = "white" if piece[0] == 'W' else "black"
        
        self.canvas.create_text(
            x, y,
            text=symbol,
            font=("Arial", 50),
            fill=color,
            tags=f"piece_{file}_{rank}"
        )
    
    def on_square_click(self, event):
        """Handle square click - select piece or move"""
        file = event.x // self.square_size
        rank = 7 - (event.y // self.square_size)
        
        clicked_square = (rank, file)
        clicked_piece = self.board.get_piece(rank, file)
        
        # If no piece is selected yet, select a piece
        if self.selected_piece is None:
            if clicked_piece:
                # Check if player is trying to move their own piece
                piece_color = "white" if clicked_piece[0] == 'W' else "black"
                if piece_color == self.current_turn:
                    self.selected_piece = clicked_piece
                    self.selected_square = clicked_square
                    
                    # Generate available moves
                    self.available_moves = self.move_generator.generate_all_moves(rank, file)
                    
                    # Highlight selected square
                    self.draw_board()
                    self.highlight_square(file, 7 - rank, "#BACA44")
                    
                    # Highlight available moves
                    for (src_r, src_c), (dest_r, dest_c) in self.available_moves:
                        self.highlight_square(dest_c, 7 - dest_r, "#7FC97F")
            return
        
        # If a piece is already selected, move it
        src_rank, src_file = self.selected_square
        dest_rank, dest_file = rank, file
        
        # Can't move to the same square
        if src_rank == dest_rank and src_file == dest_file:
            self.selected_piece = None
            self.selected_square = None
            self.draw_board()
            return
        
        # Validate the move
        if not self.move_validator.is_valid_move(src_rank, src_file, dest_rank, dest_file):
            # Invalid move, reset selection
            self.selected_piece = None
            self.selected_square = None
            self.draw_board()
            return
        
        # Make the move
        self.board.set_piece(src_rank, src_file, None)
        self.board.set_piece(dest_rank, dest_file, self.selected_piece)
        
        # Switch turns
        self.current_turn = "black" if self.current_turn == "white" else "white"
        
        # Reset selection
        self.selected_piece = None
        self.selected_square = None
        self.available_moves = []
        
        # Redraw board
        self.draw_board()
        
        # If it's black's turn, make AI move after a short delay
        if self.current_turn == "black":
            self.root.after(500, self.make_ai_move)
    
    def highlight_square(self, file, visual_rank, color):
        """Highlight a square on the board"""
        x1 = file * self.square_size
        y1 = visual_rank * self.square_size
        x2 = x1 + self.square_size
        y2 = y1 + self.square_size
        
        self.canvas.create_rectangle(x1, y1, x2, y2, outline=color, width=3)
    
    def make_ai_move(self):
        """Execute opponent move for black"""
        move = self.opponent.make_move("B")
        
        if move:
            # Switch back to white's turn
            self.current_turn = "white"
            
            # Reset selection
            self.selected_piece = None
            self.selected_square = None
            self.available_moves = []
            
            # Redraw board
            self.draw_board()
        else:
            # No moves available (checkmate or stalemate)
            messagebox.showinfo("Game Over", "Black has no legal moves!")

def run_gui():
    """Run the chess GUI"""
    root = tk.Tk()
    gui = ChessGUI(root)
    root.mainloop()
