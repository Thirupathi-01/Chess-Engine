class Board:
    def __init__(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.side_to_move = "white"
        self.setup_start_position()

    def setup_start_position(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]

        for file in range(8):
            self.board[1][file] = 'WP'  # White pawns
            self.board[6][file] = 'BP'  # Black pawns

        self.board[0][0] = self.board[0][7] = 'WR'
        self.board[7][0] = self.board[7][7] = 'BR'

        self.board[0][1] = self.board[0][6] = 'WN'
        self.board[7][1] = self.board[7][6] = 'BN'

        self.board[0][2] = self.board[0][5] = 'WB'
        self.board[7][2] = self.board[7][5] = 'BB'
        self.board[0][3] = 'WQ'
        self.board[7][3] = 'BQ'

        self.board[0][4] = 'WK'
        self.board[7][4] = 'BK'

    def get_piece(self, rank, file):
        return self.board[rank][file]

    def set_piece(self, rank, file, piece):
        self.board[rank][file] = piece

    def print_board(self):
        print("\n  a b c d e f g h")
        for rank in range(7, -1, -1):
            print(rank + 1, end=" ")
            for file in range(8):
                piece = self.board[rank][file]
                print(piece if piece else '.', end=" ")
            print(rank + 1)
        print("  a b c d e f g h\n")
