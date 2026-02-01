from collections import deque

class MoveGenerator:
    def __init__(self, board):
        self.board = board
    
    def is_enemy_piece(self, target, color):
        """Check if target is an enemy piece"""
        return target is not None and target[0] != color
    
    def generate_all_moves(self, rank, file):
        """Generate all legal moves for a piece at given position"""
        piece = self.board.get_piece(rank, file)
        if not piece:
            return []
        
        color = piece[0]
        piece_type = piece[1]
        
        if piece_type == 'P':
            return self.pawn_moves(rank, file, color)
        elif piece_type == 'N':
            return self.knight_moves(rank, file, color)
        elif piece_type == 'B':
            return self.bishop_moves(rank, file, color)
        elif piece_type == 'R':
            return self.rook_moves(rank, file, color)
        elif piece_type == 'Q':
            return self.queen_moves(rank, file, color)
        elif piece_type == 'K':
            return self.king_moves(rank, file, color)
        
        return []
    
    def rook_moves(self, start_r, start_c, color):
        """Generate rook moves using BFS (sliding in 4 directions)"""
        moves = []
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        
        for dr, dc in directions:
            q = deque()
            q.append((start_r, start_c))
            vis = [[0] * 8 for _ in range(8)]
            
            while q:
                x, y = q.popleft()
                if vis[x][y]:
                    continue
                vis[x][y] = 1
                
                nx = x + dr
                ny = y + dc
                
                if 0 <= nx < 8 and 0 <= ny < 8:
                    target = self.board.get_piece(nx, ny)
                    if target is None:
                        moves.append(((start_r, start_c), (nx, ny)))
                        q.append((nx, ny))  # Keep sliding
                    elif self.is_enemy_piece(target, color):
                        moves.append(((start_r, start_c), (nx, ny)))
                        # Stop after capturing
                    # else friendly piece → stop
        
        return moves
    
    def bishop_moves(self, start_r, start_c, color):
        """Generate bishop moves using BFS (sliding in 4 diagonal directions)"""
        moves = []
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        
        for dr, dc in directions:
            q = deque()
            q.append((start_r, start_c))
            vis = [[0] * 8 for _ in range(8)]
            
            while q:
                x, y = q.popleft()
                if vis[x][y]:
                    continue
                vis[x][y] = 1
                
                nx = x + dr
                ny = y + dc
                
                if 0 <= nx < 8 and 0 <= ny < 8:
                    target = self.board.get_piece(nx, ny)
                    if target is None:
                        moves.append(((start_r, start_c), (nx, ny)))
                        q.append((nx, ny))
                    elif self.is_enemy_piece(target, color):
                        moves.append(((start_r, start_c), (nx, ny)))
                    # else friendly piece → stop
        
        return moves
    
    def queen_moves(self, start_r, start_c, color):
        """Generate queen moves (rook + bishop)"""
        return self.rook_moves(start_r, start_c, color) + self.bishop_moves(start_r, start_c, color)
    
    def knight_moves(self, start_r, start_c, color):
        """Generate knight moves (L-shaped jumps)"""
        moves = []
        knight_offsets = [
            (2, 1), (2, -1), (-2, 1), (-2, -1),
            (1, 2), (1, -2), (-1, 2), (-1, -2)
        ]
        
        for dr, dc in knight_offsets:
            nx = start_r + dr
            ny = start_c + dc
            
            if 0 <= nx < 8 and 0 <= ny < 8:
                target = self.board.get_piece(nx, ny)
                if target is None or self.is_enemy_piece(target, color):
                    moves.append(((start_r, start_c), (nx, ny)))
        
        return moves
    
    def king_moves(self, start_r, start_c, color):
        """Generate king moves (1 square in any direction)"""
        moves = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                
                nx = start_r + dr
                ny = start_c + dc
                
                if 0 <= nx < 8 and 0 <= ny < 8:
                    target = self.board.get_piece(nx, ny)
                    if target is None or self.is_enemy_piece(target, color):
                        moves.append(((start_r, start_c), (nx, ny)))
        
        return moves
    
    def pawn_moves(self, start_r, start_c, color):
        """Generate pawn moves"""
        moves = []
        
        if color == 'W':
            direction = 1
            start_rank = 1
        else:
            direction = -1
            start_rank = 6
        
        # Forward move
        forward_rank = start_r + direction
        if 0 <= forward_rank < 8:
            if self.board.get_piece(forward_rank, start_c) is None:
                moves.append(((start_r, start_c), (forward_rank, start_c)))
                
                # Double move from starting position
                if start_r == start_rank:
                    double_rank = start_r + 2 * direction
                    if self.board.get_piece(double_rank, start_c) is None:
                        moves.append(((start_r, start_c), (double_rank, start_c)))
        
        # Diagonal captures
        for dc in [-1, 1]:
            capture_rank = start_r + direction
            capture_file = start_c + dc
            
            if 0 <= capture_rank < 8 and 0 <= capture_file < 8:
                target = self.board.get_piece(capture_rank, capture_file)
                if target and self.is_enemy_piece(target, color):
                    moves.append(((start_r, start_c), (capture_rank, capture_file)))
        
        return moves
