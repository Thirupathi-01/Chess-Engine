class MoveValidator:
    def __init__(self, board):
        self.board = board
    
    def is_valid_move(self, src_rank, src_file, dest_rank, dest_file):
        """Check if a move is valid based on piece movement rules"""
        piece = self.board.get_piece(src_rank, src_file)
        
        if not piece:
            return False
        
        # Can't capture your own piece
        dest_piece = self.board.get_piece(dest_rank, dest_file)
        if dest_piece and dest_piece[0] == piece[0]:
            return False
        
        piece_type = piece[1]  # Second character is the piece type
        
        # Route to appropriate validator
        if piece_type == 'P':
            return self.is_valid_pawn_move(src_rank, src_file, dest_rank, dest_file, piece)
        elif piece_type == 'N':
            return self.is_valid_knight_move(src_rank, src_file, dest_rank, dest_file)
        elif piece_type == 'B':
            return self.is_valid_bishop_move(src_rank, src_file, dest_rank, dest_file)
        elif piece_type == 'R':
            return self.is_valid_rook_move(src_rank, src_file, dest_rank, dest_file)
        elif piece_type == 'Q':
            return self.is_valid_queen_move(src_rank, src_file, dest_rank, dest_file)
        elif piece_type == 'K':
            return self.is_valid_king_move(src_rank, src_file, dest_rank, dest_file)
        
        return False
    
    def is_valid_pawn_move(self, src_rank, src_file, dest_rank, dest_file, piece):
        """Validate pawn moves"""
        color = piece[0]
        dest_piece = self.board.get_piece(dest_rank, dest_file)
        
        # White pawns move up (increasing rank), black pawns move down
        if color == 'W':
            direction = 1
            start_rank = 1
        else:
            direction = -1
            start_rank = 6
        
        # Moving forward
        if dest_file == src_file:
            # Single square forward
            if dest_rank == src_rank + direction and not dest_piece:
                return True
            # Double square forward from starting position
            if src_rank == start_rank and dest_rank == src_rank + 2 * direction:
                middle_piece = self.board.get_piece(src_rank + direction, src_file)
                if not dest_piece and not middle_piece:
                    return True
        
        # Diagonal capture
        if abs(dest_file - src_file) == 1 and dest_rank == src_rank + direction:
            if dest_piece:
                return True
        
        return False
    
    def is_valid_knight_move(self, src_rank, src_file, dest_rank, dest_file):
        """Validate knight moves"""
        rank_diff = abs(dest_rank - src_rank)
        file_diff = abs(dest_file - src_file)
        
        # Knight moves in L-shape: 2 squares in one direction, 1 in perpendicular
        return (rank_diff == 2 and file_diff == 1) or (rank_diff == 1 and file_diff == 2)
    
    def is_valid_bishop_move(self, src_rank, src_file, dest_rank, dest_file):
        """Validate bishop moves"""
        # Must move diagonally
        if abs(dest_rank - src_rank) != abs(dest_file - src_file):
            return False
        
        # Check if path is clear
        return self.is_path_clear(src_rank, src_file, dest_rank, dest_file)
    
    def is_valid_rook_move(self, src_rank, src_file, dest_rank, dest_file):
        """Validate rook moves"""
        # Must move horizontally or vertically
        if src_rank != dest_rank and src_file != dest_file:
            return False
        
        # Check if path is clear
        return self.is_path_clear(src_rank, src_file, dest_rank, dest_file)
    
    def is_valid_queen_move(self, src_rank, src_file, dest_rank, dest_file):
        """Validate queen moves"""
        # Queen moves like rook or bishop
        rook_move = (src_rank == dest_rank or src_file == dest_file)
        bishop_move = (abs(dest_rank - src_rank) == abs(dest_file - src_file))
        
        if not (rook_move or bishop_move):
            return False
        
        # Check if path is clear
        return self.is_path_clear(src_rank, src_file, dest_rank, dest_file)
    
    def is_valid_king_move(self, src_rank, src_file, dest_rank, dest_file):
        """Validate king moves"""
        # King moves one square in any direction
        return abs(dest_rank - src_rank) <= 1 and abs(dest_file - src_file) <= 1 and \
               (src_rank != dest_rank or src_file != dest_file)
    
    def is_path_clear(self, src_rank, src_file, dest_rank, dest_file):
        """Check if the path between two squares is clear"""
        rank_dir = 0 if src_rank == dest_rank else (1 if dest_rank > src_rank else -1)
        file_dir = 0 if src_file == dest_file else (1 if dest_file > src_file else -1)
        
        current_rank = src_rank + rank_dir
        current_file = src_file + file_dir
        
        # Check all squares in between (not including destination)
        while current_rank != dest_rank or current_file != dest_file:
            if self.board.get_piece(current_rank, current_file):
                return False
            current_rank += rank_dir
            current_file += file_dir
        
        return True
