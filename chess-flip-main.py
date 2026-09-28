from enum import Enum
x_string= ['a','b','c','d','e','f','g','h']
y_string= [1,2,3,4,5,6,7,8]
start_position= {'a1': 'ROOK',
          'b1': 'KNIGHT',
          'c1': 'BISHOP',
          'd1': 'QUEEN',
          'e1': 'KING',
          'f1': 'BISHOP',
          'g1': 'KNIGHT',
          'h1': 'ROOK',
          'a2': 'PAWN',
          'b2': 'PAWN',
          'c2': 'PAWN',
          'd2': 'PAWN',
          'e2': 'PAWN',
          'f2': 'PAWN',
          'g2': 'PAWN',
          'h2': 'PAWN',
          'a8': 'ROOK',
          'b8': 'KNIGHT',
          'c8': 'BISHOP',
          'd8': 'QUEEN',
          'e8': 'KING',
          'f8': 'BISHOP',
          'g8': 'KNIGHT',
          'h8': 'ROOK',
          'a7': 'PAWN',
          'b7': 'PAWN',
          'c7': 'PAWN',
          'd7': 'PAWN',
          'e7': 'PAWN',
          'f7': 'PAWN',
          'g7': 'PAWN',
          'h7': 'PAWN'
}

class Color (Enum):
    BLACK = 0
    WHITE = 1

class PieceType (Enum):
    ROOK = 0
    KNIGHT = 1
    BISHOP = 2
    QUEEN = 3
    KING = 4
    PAWN = 5

class Piece:
    def __init__(self, color, piece_type, position):
        self.color = color
        self.piece_type = piece_type
        self.position = position

class Board:
    def __init__(self):
        self.matrix = []                        #пустая матрица
        for i in range(8):                      #доска 8 на 8
            row = []
            for j in range(8):
                row.append(None)
            self.matrix.append(row)
        self.set_start_position()

    def set_start_position(self):                                           #перебор
        for coordinate, piece in start_position.items():
            x_index = x_string.index(coordinate[0])
            y_index = y_string.index(int(coordinate[1]))
            if y_index == 0 or y_index == 1:
                color = Color.WHITE
            elif y_index == 6 or y_index == 7:
                color = Color.BLACK
            piece_type = PieceType[piece]
            piece_object= Piece(color, piece_type, coordinate)

            self.set_cell(coordinate, piece_object)

    def get_cell(self, coordinate):          #поиск координат
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        return(self.matrix[x_index][y_index])

    def set_cell(self, coordinate, value):
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        self.matrix[x_index][y_index] = value

    def check_coordinates(self,coordinate):          #проверка наличия и правильности координат
        if coordinate[0] in x_string and int(coordinate[1]) in y_string:
            return True
        else:
            return False

board = Board()
print(board.get_cell("a7"))
print(board.get_cell("a7").color)
print(board.get_cell("a7").piece_type)
print(board.get_cell("a7").position)

