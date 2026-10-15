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

    def gen_coordinate(self, x_index, y_index):
        x_coordinate = x_string[x_index]
        y_coordinate = str(y_string[y_index])
        return(f'{x_coordinate}{y_coordinate}')

    def pawn_move(self, coordinate):
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        piece = self.get_cell(coordinate)
        if piece.color == Color.WHITE:
            directions = [
                (0, +1)
            ]
        else:
            directions = [
                (0, -1)
            ]
        if piece.color == Color.WHITE and y_index == 1:
            directions.append((0, +2))
        elif piece.color == Color.BLACK and y_index == 6:
            directions.append((0, -2))
        start_x = x_index
        start_y = y_index
        coordinate_list = []
        for x_change, y_change in directions:
            if 0 <= x_index + x_change <= 7 and 0 <= y_index + y_change <= 7:
                if abs(y_change) == 2:
                    y_index = y_index + y_change // 2
                    coordinate_pawn = self.gen_coordinate(x_index, y_index)
                    pawn_position = self.get_cell(coordinate_pawn)
                    if pawn_position != None:
                        pass
                    else:
                        y_index = y_index + y_change // 2
                        coordinate_pawn = self.gen_coordinate(x_index, y_index)
                        pawn_position = self.get_cell(coordinate_pawn)
                        if pawn_position != None:
                            pass
                        else:
                            coordinate_list.append(coordinate_pawn)
                else:
                    x_index = x_index + x_change
                    y_index = y_index + y_change
                    coordinate_pawn = self.gen_coordinate(x_index, y_index)
                    pawn_position = self.get_cell(coordinate_pawn)
                    if pawn_position != None:
                        pass
                    else:
                        coordinate_list.append(coordinate_pawn)
            else:
                pass
            x_index = start_x
            y_index = start_y
        return coordinate_list

    def pawn_attack(self, coordinate):
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        piece = self.get_cell(coordinate)
        coordinate_list = []
        if piece.color == Color.WHITE:
            y_direction = 1
        else:
            y_direction =  - 1
        for x_direction in [-1,1]:
            if 0 <= (x_index + x_direction) <= 7 and 0 <= (y_index + y_direction) <= 7:
                diagonal_move = self.gen_coordinate(x_index + x_direction, y_index + y_direction)
                coordinate_list.append(diagonal_move)
        return coordinate_list

    def rook_move(self, coordinate):
        directions = [
            (0, -1),
            (0, 1),
            (-1, 0),
            (1, 0),
        ]
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        start_x = x_index
        start_y = y_index
        piece = self.get_cell(coordinate)
        coordinate_list = []
        for x_change, y_change in directions:
            while 0<= x_index + x_change <=7 and 0<= y_index + y_change <=7:
                x_index = x_index + x_change
                y_index = y_index + y_change
                coordinate_rook = self.gen_coordinate(x_index, y_index)
                rook_position = self.get_cell(coordinate_rook)
                if rook_position != None:
                    if rook_position.color == piece.color:
                        break
                    else:
                        coordinate_list.append(coordinate_rook)
                    break
                else:
                    coordinate_list.append(coordinate_rook)
            x_index = start_x
            y_index = start_y
        return coordinate_list

    def bishop_move(self, coordinate):
        directions = [
            (+1, -1),
            (-1, -1),
            (-1, +1),
            (+1, +1)
        ]
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        start_x = x_index
        start_y = y_index
        piece = self.get_cell(coordinate)
        coordinate_list = []
        for x_change, y_change in directions:
            while 0<= x_index + x_change <=7 and 0 <= y_index + y_change <= 7:
                x_index = x_index + x_change
                y_index = y_index + y_change
                coordinate_bishop = self.gen_coordinate(x_index, y_index)
                bishop_position = self.get_cell(coordinate_bishop)
                if bishop_position != None:
                    if bishop_position.color == piece.color:
                        break
                    else:
                        coordinate_list.append(coordinate_bishop)
                    break
                else:
                    coordinate_list.append(coordinate_bishop)
            x_index = start_x
            y_index = start_y
        return coordinate_list

    def knight_move(self, coordinate):
        directions = [
            (+2, +1),
            (-2, -1),
            (-2, +1),
            (+2, -1),
            (+1, +2),
            (+1, -2),
            (-1, +2),
            (-1, -2),
        ]
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        start_x = x_index
        start_y = y_index
        piece = self.get_cell(coordinate)
        coordinate_list = []
        for x_change, y_change in directions:
            if 0<= x_index + x_change <=7 and 0 <= y_index + y_change <= 7:
                x_index = x_index + x_change
                y_index = y_index + y_change
                coordinate_knight = self.gen_coordinate(x_index, y_index)
                knight_position = self.get_cell(coordinate_knight)
                if knight_position != None:
                    if knight_position.color == piece.color:
                        pass
                    else:
                        coordinate_list.append(coordinate_knight)
                else:
                    coordinate_list.append(coordinate_knight)
            x_index = start_x
            y_index = start_y
        return coordinate_list

    def queen_move(self, coordinate):
        directions = [
            (+1, 0),
            (-1, 0),
            (0, -1),
            (0, +1),
            (+1, -1),
            (+1, +1),
            (-1, -1),
            (-1, +1)
        ]
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        start_x = x_index
        start_y = y_index
        piece = self.get_cell(coordinate)
        coordinate_list = []
        for x_change, y_change in directions:
            while 0<= x_index + x_change <=7 and 0 <= y_index + y_change <= 7:
                x_index = x_index + x_change
                y_index = y_index + y_change
                coordinate_queen = self.gen_coordinate(x_index, y_index)
                queen_position = self.get_cell(coordinate_queen)
                if queen_position != None:
                    if queen_position.color == piece.color:
                        break
                    else:
                        coordinate_list.append(coordinate_queen)
                        break
                else:
                    coordinate_list.append(coordinate_queen)
            x_index = start_x
            y_index = start_y
        return coordinate_list

    def king_move(self, coordinate):
        directions = [
            (+1, 0),
            (-1, 0),
            (0, -1),
            (0, +1),
            (+1, -1),
            (+1, +1),
            (-1, -1),
            (-1, +1)
        ]
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        start_x = x_index
        start_y = y_index
        piece = self.get_cell(coordinate)
        coordinate_list = []
        for x_change, y_change in directions:
            if 0<= x_index + x_change <=7 and 0 <= y_index + y_change <= 7:
                x_index = x_index + x_change
                y_index = y_index + y_change
                coordinate_king = self.gen_coordinate(x_index, y_index)
                king_position = self.get_cell(coordinate_king)
                if king_position != None:
                    if king_position.color == piece.color:
                        pass
                    else:
                        coordinate_list.append(coordinate_king)
                else:
                    coordinate_list.append(coordinate_king)
            x_index = start_x
            y_index = start_y
        return coordinate_list

    def possible_move(self, coordinate):
        piece = self.get_cell(coordinate)
        if piece is None:
            return False
        elif piece.piece_type == PieceType.ROOK:
            possible_rook = self.rook_move(coordinate)
            return possible_rook
        elif piece.piece_type == PieceType.KNIGHT:
            possible_knight = self.knight_move(coordinate)
            return possible_knight
        elif piece.piece_type == PieceType.BISHOP:
            possible_bishop = self.bishop_move(coordinate)
            return possible_bishop
        elif piece.piece_type == PieceType.QUEEN:
            possible_queen = self.queen_move(coordinate)
            return possible_queen
        elif piece.piece_type == PieceType.KING:
            possible_king = self.king_move(coordinate)
            return possible_king
        else:
            possible_pawn = self.pawn_move(coordinate)
            pawn_attack = self.pawn_attack(coordinate)
            for attack_coordinate in pawn_attack:
                attack_piece = self.get_cell(attack_coordinate)
                if attack_piece:
                    if attack_piece.color == piece.color:
                        pass
                    else:
                        possible_pawn.append(attack_coordinate)
            return possible_pawn

    def legal_move(self, coordinate):
        piece = self.get_cell(coordinate)
        if piece is None:
            return False
        legal_moves = self.possible_move(coordinate)
        offered_moves = []
        for candidate_positions in legal_moves:
            attack_found = False
            target_piece = self.get_cell(candidate_positions)
            self.set_cell(coordinate, None)
            self.set_cell(candidate_positions, piece)
            for row in self.matrix:
                for cell in row:
                    if cell != None:
                        if cell.piece_type == PieceType.KING:
                            if cell.color == piece.color:
                                if piece.piece_type == PieceType.KING:
                                    king_positions = candidate_positions
                                else:
                                    king_positions = cell.position

            for row in self.matrix:
                for cell in row:
                    if cell != None:
                        if cell.piece_type == PieceType.PAWN:
                            if piece.color != cell.color:
                                pawn_positions = cell.position
                                pawn_break = self.pawn_attack(pawn_positions)

                                if king_positions in pawn_break:
                                    attack_found = True

                        if cell.piece_type == PieceType.ROOK:
                            if piece.color != cell.color:
                                rook_positions = cell.position
                                rook_break = self.rook_move(rook_positions)

                                if king_positions in rook_break:
                                    attack_found = True

                        if cell.piece_type == PieceType.KNIGHT:
                            if piece.color != cell.color:
                                knight_positions = cell.position
                                knight_break = self.knight_move(knight_positions)

                                if king_positions in knight_break:
                                    attack_found = True

                        if cell.piece_type == PieceType.BISHOP:
                            if piece.color != cell.color:
                                bishop_positions = cell.position
                                bishop_break = self.bishop_move(bishop_positions)

                                if king_positions in bishop_break:
                                    attack_found = True

                        if cell.piece_type == PieceType.QUEEN:
                            if piece.color != cell.color:
                                queen_positions = cell.position
                                queen_break = self.queen_move(queen_positions)

                                if king_positions in queen_break:
                                    attack_found = True

                        if cell.piece_type == PieceType.KING:
                            if piece.color != cell.color:
                                enemy_king_positions = cell.position
                                king_break = self.king_move(enemy_king_positions)

                                if king_positions in king_break:
                                    attack_found = True

            if attack_found:
               pass
            else:
                offered_moves.append(candidate_positions)

            self.set_cell(coordinate, piece)
            self.set_cell(candidate_positions, target_piece)
        return offered_moves

    def make_move(self, start, target):
        start_move = self.get_cell(start)
        if start_move == None:
            return False

        legal = self.legal_move(start)
        if target in legal:
            self.set_cell(start, None)
            self.set_cell(target, start_move)
            start_move.position = target
            return True
        else:
            return False

    def attacked_positions(self, coordinate):
        piece = self.get_cell(coordinate)
        if piece is None:
            return []
        elif piece.piece_type == PieceType.PAWN:
            return self.pawn_attack(coordinate)
        elif piece.piece_type == PieceType.ROOK:
            return self.rook_move(coordinate)
        elif piece.piece_type == PieceType.KNIGHT:
            return self.knight_move(coordinate)
        elif piece.piece_type == PieceType.BISHOP:
            return self.bishop_move(coordinate)
        elif piece.piece_type == PieceType.QUEEN:
            return self.queen_move(coordinate)
        elif piece.piece_type == PieceType.KING:
            return self.king_move(coordinate)

    def is_in_check(self, color):
        king_position = None
        for x_index in range(8):
            for y_index in range(8):
                piece = self.matrix[x_index][y_index]
                if piece is not None and piece.piece_type == PieceType.KING and piece.color == color:
                    king_position = piece.position
                    break
            if king_position is not None:
                break
        if king_position is None:
            return False

        for x_index in range(8):
            for y_index in range(8):
                piece = self.matrix[x_index][y_index]
                if piece is not None and piece.color != color:
                    attacks = self.attacked_positions(piece.position)
                    if king_position in attacks:
                        return True
        return False


class Player:
    def __init__(self, color):
        self.color = color

player_1 = Player(Color.WHITE)
player_2 = Player(Color.BLACK)

class Move:
    def __init__(self, player, move_from, move_to, capture_piece, piece):
        self.player = player
        self.move_from = move_from
        self.move_to = move_to
        self.capture_piece = capture_piece
        self.piece = piece


class Game:
    def __init__(self, player_1, player_2, board):
        self.player_1 = player_1
        self.player_2 = player_2
        self.board = board
        self.current_player = player_1
        self.move_history = []

    def make_move(self, start, target):
        piece = self.board.get_cell(start)
        capture_piece = self.board.get_cell(target)
        if piece == None:
            return False
        if self.current_player == self.player_1:
            if self.current_player.color == piece.color:
                result = self.board.make_move(start, target)
                if result:
                    self.move_history.append(Move(self.current_player, start, target, capture_piece, piece))
                    self.current_player = self.player_2
                    return True
                else:
                    return False
            else:
                return False
        else:
            if self.current_player.color == piece.color:
                result = self.board.make_move(start, target)
                if result:
                    self.move_history.append(Move(self.current_player, start, target, capture_piece, piece))
                    self.current_player = self.player_1
                    return True
                else:
                    return False
            else:
                return False

    def undo_move(self):
        if self.move_history == []:
            return False
        else:
            last_move = self.move_history.pop()
            piece_move = self.board.get_cell(last_move.move_to)
            self.board.set_cell(last_move.move_to, None)
            self.board.set_cell(last_move.move_from, piece_move)
            piece_move.position = last_move.move_from
            if last_move.capture_piece is not None:
                self.board.set_cell(last_move.move_to, last_move.capture_piece)
                last_move.capture_piece.position = last_move.move_to
            self.current_player = last_move.player
            return True








