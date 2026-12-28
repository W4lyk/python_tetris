from random import randint
from os import system
pieces = [
    [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [1, 1, 1, 1],
        [0, 0, 0, 0]],
    [
        [0, 0, 1], 
        [1, 1, 1],
        [0, 0, 0]],
    [
        [1, 0, 0], 
        [1, 1, 1],
        [0, 0, 0]],
    [
        [0, 1, 1], 
        [1, 1, 0],
        [0, 0, 0]],
    [
        [1, 1, 0], 
        [0, 1, 1],
        [0, 0, 0]],
    [
        [0, 1, 0], 
        [1, 1, 1],
        [0, 0, 0]],
    [
        [1, 1], 
        [1, 1]]
    ]
sprites = [
    "blocks\\0.png",
    "blocks\\1.png",
    "blocks\\2.png",
    "blocks\\3.png",
    "blocks\\4.png",
    "blocks\\5.png",
    "blocks\\6.png",
    "blocks\\7.png",
]
right_wall_kicks = {
    0 : [[0, 0], [-1, 0], [-1,+1], [0,-2], [-1,-2]],
    1 : [[0, 0], [+1, 0], [+1,-1], [0,+2], [+1,+2]],
    2 : [[0, 0], [+1, 0], [+1,+1], [0,-2], [+1,-2]],
    3 : [[0, 0], [-1, 0], [-1,-1], [0,+2], [-1,+2]]
     }
left_wall_kicks = {
    1 : [[0, 0], [+1, 0], [+1,-1], [0,+2], [+1,+2]],
    2 : [[0, 0], [-1, 0], [-1,+1], [0,-2], [-1,-2]],
    3 : [[0, 0], [-1, 0], [-1,-1], [0,+2], [-1,+2]],
    0 : [[0, 0], [+1, 0], [+1,+1], [0,-2], [+1,-2]]
     }
def rand_piece():
    global pieces
    return randint(0, len(pieces))
def check_index(array, thing):
    for i in range(len(array)):
        if thing == array[i]:
            return i
class Board:
    def __init__(self) -> None:
        self.board = [[0 for _ in range(10)] for _ in range(20)]
    def spawn(self, piece):
        for row in range(len(piece.piece)):
            for value in range(len(piece.piece[row])):
                self.board[row + piece.pos[0]][piece.pos[1] + value] += piece.piece[row][value]
    def wipe_1s(self):
        for row in range(len(self.board)):
            for value in range(len(self.board[row])):
                if self.board[row][value] == 1:
                    self.board[row][value] = 0
    def clear_lines(self):
        i = 0
        while i < len(self.board):
            if self.board[i] == [2 for _ in range(10)]:
                del self.board[i]
                self.board = [[0 for _ in range(10)]] + self.board
                i = 0
            else:
                i += 1
    def correct_nums(self):
        for row in range(len(self.board)):
            for value in range(len(self.board[row])):
                if self.board[row][value] > 2:
                    self.board[row][value] = 2
    def turn_permanent(self):
        for row in range(len(self.board)):
            for value in range(len(self.board[row])):
                if self.board[row][value] == 1:
                    self.board[row][value] *= 2
class Piece:
    def __init__(self) -> None:
        self.index = randint(0, len(pieces)-1)
        self.og_piece = pieces[self.index]
        self.rotated = self.og_piece.copy()
        self.rotation_stage = 0
        self.piece = self.og_piece.copy()
        self.sprite = sprites[self.index]
        self.pos = [0, 3]
    def rotate(self, direction):
        temp = [row[:] for row in self.og_piece]
        for i in range(4 + direction):
            for row in range(len(self.rotated)):
                for col in range(len(self.rotated)):
                    temp[len(self.rotated) - 1 -col][row] = self.rotated[row][col]
        self.rotated = [row[:] for row in temp]
        self.piece = [row[:] for row in temp]
    def strip(self):
        i = 0
        j = 0
        while i < len(self.piece):
            if set(self.piece[i]) == {0}:
                del self.piece[i]
                i = 0
            else:
                i += 1
        while j < len(self.piece[0]):
            column = [row[j] for row in self.piece]
            if set(column) == {0}:
                for k in self.piece:
                    del k[j]
                    j += 0
            else:
                j += 1
    def overlap(self, board: Board, ToRight: int = 0, Down: int = 0) -> bool:
        y, x = self.pos
        x += ToRight
        y += Down
        for row in range(len(self.piece)):
            for value in range(len(self.piece[row])):
                if board.board[row + y][value + x] + self.piece[row][value] > 2:
                    return True
        return False
    def wall_kick(self, board):
        ...
if __name__ == "__main__":
    board = Board()
    piece = Piece()
    while piece.pos[0] + len(piece.piece) < len(board.board):
        system("cls")
        piece.pos[0] += 1
        board.wipe_1s()
        board.spawn(piece)
        for row in board.board:
            for value in row:
                print("[]" if value == 1 else "  ", end="")
            print()