import random
from .move_generator import MoveGenerator

class Opponent:
    def __init__(self, board):
        self.board = board
        self.move_generator = MoveGenerator(board)
    
    def get_best_move(self, color):
        """Get a random legal move for the given color"""
        # Generate all possible moves for all pieces of this color
        all_moves = []
        
        for rank in range(8):
            for file in range(8):
                piece = self.board.get_piece(rank, file)
                if piece and piece[0] == color:
                    moves = self.move_generator.generate_all_moves(rank, file)
                    all_moves.extend(moves)
        
        # If no moves available, return None
        if not all_moves:
            return None
        
        # Pick a random move
        return random.choice(all_moves)
    
    def make_move(self, color):
        """Make a random move for the opponent"""
        move = self.get_best_move(color)
        
        if move:
            (src_r, src_c), (dest_r, dest_c) = move
            piece = self.board.get_piece(src_r, src_c)
            
            # Make the move
            self.board.set_piece(src_r, src_c, None)
            self.board.set_piece(dest_r, dest_c, piece)
            
            return move
        
        return None
