import chess
import chess.engine
from enum import Enum
from threading import RLock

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
        self.matrix = []
        self.castling_rights = {
            "white_short": True,
            "white_long": True,
            "black_short": True,
            "black_long": True
        }
        self.initial_move = None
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

    def rook_attack(self,coordinate):
        directions = [
            (0, -1),
            (0, 1),
            (-1, 0),
            (1, 0),
        ]
        x_index = x_string.index(coordinate[0])
        y_index = y_string.index(int(coordinate[1]))
        piece = self.get_cell(coordinate)
        coordinate_list = []
        start_x = x_index
        start_y = y_index
        for x_change, y_change in directions:
            x_index = start_x
            y_index = start_y
            while 0 <= x_index + x_change <= 7 and 0 <= y_index + y_change <= 7:
                x_index = x_index + x_change
                y_index = y_index + y_change
                coordinate_rook = self.gen_coordinate(x_index, y_index)
                rook_position = self.get_cell(coordinate_rook)
                if rook_position != None:
                    coordinate_list.append(coordinate_rook)
                    break
                else:
                    coordinate_list.append(coordinate_rook)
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

    def bishop_attack(self,coordinate):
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
        coordinate_list = []
        for x_change, y_change in directions:
            x_index = start_x
            y_index = start_y
            while 0 <= x_index + x_change <= 7 and 0 <= y_index + y_change <= 7:
                x_index = x_index + x_change
                y_index = y_index + y_change
                coordinate_bishop = self.gen_coordinate(x_index, y_index)
                bishop_position = self.get_cell(coordinate_bishop)
                if bishop_position != None:
                    coordinate_list.append(coordinate_bishop)
                    break
                else:
                    coordinate_list.append(coordinate_bishop)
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

    def queen_attack(self,coordinate):
        queen_rook = self.rook_attack(coordinate)
        queen_rook.extend(self.bishop_attack(coordinate))
        return queen_rook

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

    def king_attack(self, coordinate):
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
        coordinate_list = []
        for x_change, y_change in directions:
            x_index = start_x
            y_index = start_y
            if 0<= x_index + x_change <=7 and 0 <= y_index + y_change <= 7:
                x_index = x_index + x_change
                y_index = y_index + y_change
                coordinate_king = self.gen_coordinate(x_index, y_index)
                coordinate_list.append(coordinate_king)
        return coordinate_list

    def find_king(self, color):
        for x_index in range(8):
            for y_index in range(8):
                piece = self.matrix[x_index][y_index]

                if piece is not None and piece.piece_type == PieceType.KING and piece.color == color:
                    return self.gen_coordinate(x_index, y_index)
        return None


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

    def legal_move(self, coordinate, en_passant_target=None):
        piece = self.get_cell(coordinate)
        if piece is None:
            return False
        legal_moves = self.possible_move(coordinate)
        if en_passant_target is not None:
            legal_moves.append(en_passant_target)
        offered_moves = []
        for candidate_positions in legal_moves:
            target_piece = self.get_cell(candidate_positions)
            if (
                    target_piece is not None
                    and target_piece.piece_type == PieceType.KING
            ):
                continue
            captured_position = None
            captured_piece = None

            if candidate_positions == en_passant_target:
                captured_position = candidate_positions[0] + coordinate[1]
                captured_piece = self.get_cell(captured_position)
            try:
                if captured_position is not None:
                    self.set_cell(captured_position, None)
                self.set_cell(coordinate, None)
                self.set_cell(candidate_positions, piece)

                if not self.is_in_check(piece.color):
                    offered_moves.append(candidate_positions)

            finally:
                self.set_cell(coordinate, piece)
                self.set_cell(candidate_positions, target_piece)

                if captured_position is not None:
                    self.set_cell(captured_position, captured_piece)
        return offered_moves

    def make_move(self, start, target, en_passant_target=None):
        start_move = self.get_cell(start)
        if start_move == None:
            return False

        legal = self.legal_move(start, en_passant_target)
        if target in legal:
            self.set_cell(start, None)
            if en_passant_target == target:
                captured_position = target[0] + start[1]
                self.set_cell(captured_position, None)
            self.set_cell(target, start_move)
            start_move.position = target
            return True
        else:
            return False

    def execute_castling(self, king_start, king_target, rook_start, rook_target):
        start_king = self.get_cell(king_start)
        end_king = self.get_cell(king_target)
        start_rook = self.get_cell(rook_start)
        end_rook = self.get_cell(rook_target)
        if (start_king is None or start_rook is None) or (end_king is not None or end_rook is not None):
            return False

        self.set_cell(king_start, None)
        self.set_cell(rook_start, None)

        self.set_cell(king_target, start_king)
        self.set_cell(rook_target, start_rook)

        start_king.position = king_target
        start_rook.position = rook_target

        return True


    def attacked_positions(self, coordinate):
        piece = self.get_cell(coordinate)
        if piece is None:
            return []
        elif piece.piece_type == PieceType.PAWN:
            return self.pawn_attack(coordinate)
        elif piece.piece_type == PieceType.ROOK:
            return self.rook_attack(coordinate)
        elif piece.piece_type == PieceType.KNIGHT:
            return self.knight_move(coordinate)
        elif piece.piece_type == PieceType.BISHOP:
            return self.bishop_attack(coordinate)
        elif piece.piece_type == PieceType.QUEEN:
            return self.queen_attack(coordinate)
        elif piece.piece_type == PieceType.KING:
            return self.king_attack(coordinate)

    def get_piece_legal_moves(self, start, move_history):
        piece = self.get_cell(start)

        if piece is None:
            return []

        en_passant_target = None

        if piece.piece_type == PieceType.PAWN:
            for target in self.pawn_attack(start):
                if self.en_passant(
                        start, target, piece.color, move_history
                ):
                    en_passant_target = target
                    break

        legal_moves = self.legal_move(start, en_passant_target)

        if piece.piece_type == PieceType.KING:
            castling_moves = {
                "e1": ["g1", "c1"],
                "e8": ["g8", "c8"]
            }
            for target in castling_moves.get(start, []):
                if self.castling(start, target, move_history):
                    legal_moves.append(target)

        return legal_moves

    def has_legal_moves(self, color, move_history=()):
        for x_index in range(8):
            for y_index in range(8):
                piece = self.matrix[x_index][y_index]

                if piece is not None and piece.color == color:
                    coordinate = self.gen_coordinate(x_index, y_index)

                    if self.get_piece_legal_moves(coordinate, move_history):
                        return True

        return False

    def is_in_check(self, color):
        king_position = self.find_king(color)
        if king_position is None:
            return False

        for x_index in range(8):
            for y_index in range(8):
                piece = self.matrix[x_index][y_index]
                if piece is not None and piece.color != color:
                    coordinate = self.gen_coordinate(x_index, y_index)
                    attacks = self.attacked_positions(coordinate)
                    if king_position in attacks:
                        return True
        return False

    def is_checkmate(self, color, move_history=()):
        moves = self.has_legal_moves(color, move_history)
        in_check = self.is_in_check(color)
        if in_check and not moves:
            return True
        return False

    def is_stalemate(self, color, move_history=()):
        moves = self.has_legal_moves(color, move_history)
        in_check = self.is_in_check(color)
        if not in_check and not moves:
            return True
        return False

    def castling(self, king_position,target_position, move_history):
        castling_operations = {
        'white_short': {
            'allowed': self.castling_rights['white_short'],
            'color': Color.WHITE,
            'king': ('e1', 'g1'),
            'rook': ('h1', 'f1'),
            'empty_cells': ['f1', 'g1'],
            'king_path' : ['f1', 'g1'],
        },
        'white_long': {
            'allowed': self.castling_rights['white_long'],
            'color': Color.WHITE,
            'king': ('e1', 'c1'),
            'rook': ('a1', 'd1'),
            'empty_cells': ['b1', 'c1', 'd1'],
            'king_path': ['d1', 'c1']
        },
        'black_short': {
            'allowed': self.castling_rights['black_short'],
            'color': Color.BLACK,
            'king': ('e8', 'g8'),
            'rook': ('h8', 'f8'),
            'empty_cells': ['f8', 'g8'],
            'king_path': ['f8', 'g8'],
        },
        'black_long': {
            'allowed': self.castling_rights['black_long'],
            'color': Color.BLACK,
            'king': ('e8', 'c8'),
            'rook': ('a8', 'd8'),
            'empty_cells': ['b8', 'c8', 'd8'],
            'king_path': ['d8', 'c8']
        }
        }

        if king_position == 'e1' and target_position == 'g1':
            castling_type = castling_operations['white_short']
        elif king_position == 'e1' and target_position == 'c1':
            castling_type = castling_operations['white_long']
        elif king_position == 'e8' and target_position == 'g8':
            castling_type = castling_operations['black_short']
        elif king_position == 'e8' and target_position == 'c8':
            castling_type = castling_operations['black_long']
        else:
            return False

        if not castling_type['allowed']:
            return False

        king_castling = castling_type['king']
        rook_castling = castling_type['rook']
        empty_cells_castling = castling_type['empty_cells']
        castling_color = castling_type['color']
        path_castling = castling_type['king_path']
        king = self.get_cell(king_castling[0])
        rook = self.get_cell(rook_castling[0])
        if king is not None and rook is not None:
            if king.piece_type == PieceType.KING and king.color == castling_color:
                if rook.piece_type == PieceType.ROOK and rook.color == castling_color:
                    if any(move.piece is king for move in move_history) or any(
                            move.piece is rook for move in move_history):
                        return False
                    for cell in empty_cells_castling:
                        if self.get_cell(cell) is not None:
                            return False

                    if self.is_in_check(king.color):
                        return False
                    for x_index in range(8):
                        for y_index in range(8):
                            piece = self.matrix[x_index][y_index]
                            if piece is not None and piece.color != king.color:
                                piece_position = piece.position
                                positions = self.attacked_positions(piece_position)
                                if any(cell in positions for cell in path_castling):
                                    return False
                    return True
        return False

    def pawn_change(self, position, piece_type):
        piece_position = self.get_cell(position)
        pawn_positions = {
            Color.WHITE: ('a8', 'b8','c8','d8','e8','f8','g8','h8'),
            Color.BLACK : ('a1', 'b1','c1','d1','e1','f1','g1','h1')
        }
        if piece_position is None:
            return False

        pawn_coordinate = pawn_positions[piece_position.color]

        if piece_position.piece_type is not PieceType.PAWN:
            return False

        if position not in pawn_coordinate:
            return False

        if piece_type not in (PieceType.KNIGHT,
                          PieceType.ROOK,
                          PieceType.QUEEN,
                          PieceType.BISHOP
                          ):
            return False

        piece = Piece(piece_position.color, piece_type, position)
        self.set_cell(position, piece)
        return True

    def en_passant(self, start, target, color, move_history):
        piece_position = self.get_cell(start)
        en_passant_positions = {
            Color.WHITE: {
                'start_rank': '5',
                'target_rank': '6',
                'enemy_start_rank': '7',
                'enemy_end_rank': '5'
            },
            Color.BLACK: {
                'start_rank': '4',
                'target_rank': '3',
                'enemy_start_rank': '2',
                'enemy_end_rank': '4'
            }
        }

        if piece_position is None:
            return False

        if piece_position.piece_type is not PieceType.PAWN:
            return False

        if piece_position.color != color:
            return False
        piece_coordinate = en_passant_positions[color]

        if start[1] != piece_coordinate['start_rank']:
            return False

        if target[1] != piece_coordinate['target_rank']:
            return False

        start_x = x_string.index(start[0])
        target_x = x_string.index(target[0])

        if abs(start_x - target_x) != 1:
            return False

        if self.get_cell(target) is not None:
            return False

        enemy_position = target[0] + piece_coordinate['enemy_end_rank']

        enemy_piece = self.get_cell(enemy_position)

        if (enemy_piece is None
                or enemy_piece.piece_type is not PieceType.PAWN
                or enemy_piece.color == color):
            return False

        if move_history:
            last_move = move_history[-1]
        else:
            last_move = self.initial_move

        if last_move is None:
            return False

        if last_move.move_to != enemy_position:
            return False

        enemy_start = target[0] + piece_coordinate['enemy_start_rank']

        if last_move.move_from != enemy_start:
            return False

        if last_move.piece is not enemy_piece:
            return False
        return True

    def is_insufficient_material(self):
        pieces = []

        for x_index in range(8):
            for y_index in range(8):
                piece = self.matrix[x_index][y_index]
                if piece is not None and piece.piece_type is not PieceType.KING:
                    pieces.append(piece)

        if len(pieces) == 0:
            return True

        if len(pieces) == 1:
            if pieces[0].piece_type is PieceType.BISHOP or pieces[0].piece_type is PieceType.KNIGHT:
                return True
            else:
                return False

        if len(pieces) == 2:
            if (pieces[0].piece_type is PieceType.BISHOP
                    and pieces[1].piece_type is PieceType.BISHOP):
                position = pieces[0].position
                x_index = x_string.index(position[0])
                y_index = y_string.index(int(position[1]))

                color_1 = (x_index + y_index) % 2

                position = pieces[1].position
                x_index = x_string.index(position[0])
                y_index = y_string.index(int(position[1]))

                color_2 = (x_index + y_index) % 2

                if color_1 == color_2:
                    return True
                else:
                    return False
        return False

class Player:
    def __init__(self, color):
        self.color = color

player_1 = Player(Color.WHITE)
player_2 = Player(Color.BLACK)

class Move:
    def __init__(self, player, move_from, move_to, capture_piece, piece, is_en_passant=False, is_castling=False, is_promotion=False, promotion_piece_type=None):
        self.player = player
        self.move_from = move_from
        self.move_to = move_to
        self.capture_piece = capture_piece
        self.piece = piece
        self.is_en_passant = is_en_passant
        self.is_castling = is_castling
        self.is_promotion = is_promotion
        self.promotion_piece_type = promotion_piece_type


class Game:
    def __init__(self, player_1, player_2, board, evaluator=None):
        self.player_1 = player_1
        self.player_2 = player_2
        self.board = board
        self.current_player = player_1
        self.move_history = []
        self.game_over = False
        self.total_points = 0
        self.points_history = []
        self.evaluator = evaluator
        self.analysis_board = chess.Board() if evaluator is not None else None
        self.pending_scores = []
        self.lock = RLock()

    def is_game_over(self):
        color = self.current_player.color

        return (
                self.board.is_checkmate(color, self.move_history)
                or self.board.is_stalemate(color, self.move_history)
                or self.board.is_insufficient_material()
        )

    def complete_move(self, move):
        self.process_move_score(move)
        self.move_history.append(move)
        self.current_player = (
            self.player_2 if self.current_player == self.player_1
            else self.player_1
        )
        self.game_over = self.is_game_over()

    def add_points(self, points):
        self.points_history.append(points)

        if points is not None:
            self.total_points += points

    def remove_points(self):
        if self.points_history:
            points = self.points_history.pop()

            if points is not None:
                self.total_points -= points
            else:
                self.pending_scores = [
                    item for item in self.pending_scores
                    if item[0] != len(self.points_history)
                ]

    def process_pending_scores(self):
        with self.lock:
            if self.evaluator is None:
                return

            processed = 0

            for index, position, player_move in self.pending_scores:
                try:
                    points = self.calculate_move_points(position, player_move)
                except (chess.engine.EngineError, TimeoutError, OSError):
                    try:
                        self.evaluator.restart()
                    except (chess.engine.EngineError, TimeoutError, OSError):
                        break

                    break

                self.points_history[index] = points
                self.total_points += points
                processed += 1

            self.pending_scores = self.pending_scores[processed:]

    def convert_move(self, move):
        uci = move.move_from + move.move_to
        if move.is_promotion:
            promotion_types = {
                PieceType.QUEEN: "q",
                PieceType.ROOK: "r",
                PieceType.BISHOP: "b",
                PieceType.KNIGHT: "n"
            }
            uci += promotion_types[move.promotion_piece_type]
        return chess.Move.from_uci(uci)

    def process_move_score(self, move):
        if self.evaluator is None:
            return

        if self.pending_scores:
            self.process_pending_scores()

        player_move = self.convert_move(move)

        if player_move not in self.analysis_board.legal_moves:
            raise ValueError('Chess boards are out of sync')

        position_before = self.analysis_board.copy()
        try:
            points = self.calculate_move_points(self.analysis_board, player_move)

        except chess.engine.EngineError:
            self.pending_scores.append(
                (len(self.points_history), position_before, player_move)
            )
            points = None

        self.analysis_board.push(player_move)
        self.add_points(points)

    def get_legal_moves(self, start):
        with self.lock:
            if self.game_over or self.is_game_over():
                return []

            if not (
                    isinstance(start, str)
                    and len(start) == 2
                    and start[0] in "abcdefgh"
                    and start[1] in "12345678"
            ):
                return []

            piece = self.board.get_cell(start)

            if piece is None:
                return []

            if piece.color != self.current_player.color:
                return []

            return self.board.get_piece_legal_moves(
                start, self.move_history
            )

    def handle_castling(self, start, target, piece):
        castling_moves = [
            ('e1', 'g1'),
            ('e1', 'c1'),
            ('e8', 'g8'),
            ('e8', 'c8'),
        ]
        if piece is None:
            return False
        if (start, target) not in castling_moves or piece.piece_type != PieceType.KING:
            return False
        if self.current_player.color != piece.color:
            return False
        if self.board.castling(start, target, self.move_history) is False:
            return False
        castling_rooks = {
            ('e1', 'g1'): ('h1', 'f1'),
            ('e1', 'c1'): ('a1', 'd1'),
            ('e8', 'g8'): ('h8', 'f8'),
            ('e8', 'c8'): ('a8', 'd8'),
            }
        rook_start, rook_target = castling_rooks[(start, target)]
        move_castling = self.board.execute_castling(
            start, target, rook_start, rook_target
        )
        if not move_castling:
            return False

        move = Move(
            self.current_player,
            start,
            target,
            None,
            piece,
            is_castling=True
        )
        self.complete_move(move)
        return True

    def calculate_move_points(self, board, player_move):
        if self.evaluator is None:
            return 0

        return self.evaluator.score_move(board, player_move)

    def is_promotion(self, piece, target):
        promotion_ranks = {
            Color.WHITE: '8',
            Color.BLACK: '1'
        }
        is_promotion = (
                piece.piece_type is PieceType.PAWN
                and target[1] == promotion_ranks[piece.color]
        )
        return is_promotion

    def is_valid_promotion(self, promotion_piece_type):
        if promotion_piece_type not in (
                PieceType.QUEEN,
                PieceType.ROOK,
                PieceType.BISHOP,
                PieceType.KNIGHT
        ):
            return False
        return True

    def get_captured_piece(self, start, target, is_en_passant):
        if is_en_passant:
            captured_position = target[0] + start[1]
            return self.board.get_cell(captured_position)
        return self.board.get_cell(target)

    def make_move(self, start, target, promotion_piece_type=None):
        with self.lock:
            if self.game_over or self.is_game_over():
                return False

            if not (
                    isinstance(start, str)
                    and isinstance(target, str)
                    and len(start) == 2
                    and len(target) == 2
                    and start[0] in "abcdefgh"
                    and target[0] in "abcdefgh"
                    and start[1] in "12345678"
                    and target[1] in "12345678"
            ):
                return False
            piece = self.board.get_cell(start)

            if promotion_piece_type is not None and (
                    piece is None
                    or piece.piece_type != PieceType.PAWN
            ):
                return False

            castling_moves = [
                ('e1', 'g1'),
                ('e1', 'c1'),
                ('e8', 'g8'),
                ('e8', 'c8'),
            ]
            if piece is None:
                return False

            if self.current_player.color != piece.color:
                return False

            if (start, target) in castling_moves and piece.piece_type == PieceType.KING:
                return self.handle_castling(start, target, piece)

            is_promotion = self.is_promotion(piece, target)
            is_valid_promotion = self.is_valid_promotion(promotion_piece_type)

            if not is_promotion and promotion_piece_type is not None:
                return False

            if is_promotion and not is_valid_promotion:
                return False

            is_en_passant = self.board.en_passant(
                start, target, piece.color, self.move_history
            )
            capture_piece = self.get_captured_piece(start, target, is_en_passant)

            result = self.board.make_move(
                start,
                target,
                target if is_en_passant else None
            )
            if not result:
                return False

            if is_promotion:
                self.board.pawn_change(target, promotion_piece_type)

            move = Move(
                self.current_player,
                start,
                target,
                capture_piece,
                piece,
                is_en_passant,
                is_promotion=is_promotion,
                promotion_piece_type=promotion_piece_type if is_promotion else None
            )
            self.complete_move(move)
            return True

    def undo_move(self):
        with self.lock:
            if not self.move_history:
                return False

            if self.is_game_over():
                return False

            last_move = self.move_history.pop()

            if last_move.is_promotion:
                piece_move = last_move.piece
            else:
                piece_move = self.board.get_cell(last_move.move_to)

            self.board.set_cell(last_move.move_to, None)
            self.board.set_cell(last_move.move_from, piece_move)
            piece_move.position = last_move.move_from
            castling_rooks = {
                ('e1', 'g1'): ('h1', 'f1'),
                ('e1', 'c1'): ('a1', 'd1'),
                ('e8', 'g8'): ('h8', 'f8'),
                ('e8', 'c8'): ('a8', 'd8')
            }
            if last_move.is_castling:
                rook_start, rook_target = castling_rooks[
                    (last_move.move_from, last_move.move_to)
                ]
                rook = self.board.get_cell(rook_target)
                self.board.set_cell(rook_target, None)
                self.board.set_cell(rook_start, rook)
                rook.position = rook_start

            if last_move.capture_piece is not None:
                if last_move.is_en_passant:
                    captured_position = last_move.move_to[0] + last_move.move_from[1]
                    self.board.set_cell(captured_position, last_move.capture_piece)
                    last_move.capture_piece.position = captured_position
                else:
                    self.board.set_cell(last_move.move_to, last_move.capture_piece)
                    last_move.capture_piece.position = last_move.move_to
            self.current_player = last_move.player
            self.game_over = self.is_game_over()

            if self.analysis_board is not None:
                self.analysis_board.pop()

            if self.points_history:
                self.remove_points()
            return True





    












