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
            attack_found = False
            target_piece = self.get_cell(candidate_positions)
            captured_position = None
            captured_piece = None

            if candidate_positions == en_passant_target:
                captured_position = candidate_positions[0] + coordinate[1]
                captured_piece = self.get_cell(captured_position)
                self.set_cell(captured_position, None)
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
                    attacks = self.attacked_positions(piece.position)
                    if attacks is not None and king_position in attacks:
                        return True
        return False

    def is_checkmate(self, color):
        if self.is_in_check(color) == False:
            return False
        else:
            for x_index in range(8):
                for y_index in range(8):
                    piece = self.matrix[x_index][y_index]
                    if piece is not None and piece.color == color:
                        piece_position = piece.position
                        if self.legal_move(piece_position) != []:
                            return False
        return True

    def is_stalemate(self, color):
        if self.is_in_check(color):
            return False
        else:
            for x_index in range(8):
                for y_index in range(8):
                    piece = self.matrix[x_index][y_index]
                    if piece is not None and piece.color == color:
                        piece_position = piece.position
                        if self.legal_move(piece_position) != []:
                            return False
            return True

    def castling(self, king_position,target_position, move_history):
        castling_operations = {
        'white_short': {
            'color': Color.WHITE,
            'king': ('e1', 'g1'),
            'rook': ('h1', 'f1'),
            'empty_cells': ['f1', 'g1'],
            'king_path' : ['f1', 'g1'],
        },
        'white_long': {
            'color': Color.WHITE,
            'king': ('e1', 'c1'),
            'rook': ('a1', 'd1'),
            'empty_cells': ['b1', 'c1', 'd1'],
            'king_path': ['d1', 'c1']
        },
        'black_short': {
            'color': Color.BLACK,
            'king': ('e8', 'g8'),
            'rook': ('h8', 'f8'),
            'empty_cells': ['f8', 'g8'],
            'king_path': ['f8', 'g8'],
        },
        'black_long': {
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

        if piece_position is not None:
            pawn_coordinate = pawn_positions[piece_position.color]
            if piece_position.piece_type is PieceType.PAWN:
                if position in pawn_coordinate:
                    if piece_type in (PieceType.KNIGHT,
                                      PieceType.ROOK,
                                      PieceType.QUEEN,
                                      PieceType.BISHOP
                                      ):
                        piece = Piece(piece_position.color, piece_type, position)
                        self.set_cell(position, piece)
                        return True
                    else:
                        return False
                else:
                    return False
            else:
                return False
        else:
            return False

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

        if not move_history:
            return False

        last_move = move_history[-1]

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
    def __init__(self, player, move_from, move_to, capture_piece, piece, is_en_passant=False):
        self.player = player
        self.move_from = move_from
        self.move_to = move_to
        self.capture_piece = capture_piece
        self.piece = piece
        self.is_en_passant = is_en_passant


class Game:
    def __init__(self, player_1, player_2, board):
        self.player_1 = player_1
        self.player_2 = player_2
        self.board = board
        self.current_player = player_1
        self.move_history = []

    def is_game_over(self):
        color = self.current_player.color

        return (
                self.board.is_checkmate(color)
        or self.board.is_stalemate(color)
        or self.board.is_insufficient_material()
    )

    def make_move(self, start, target, promotion_piece_type=None):
        piece = self.board.get_cell(start)
        capture_piece = self.board.get_cell(target)
        castling_moves = [
            ('e1', 'g1'),
            ('e1', 'c1'),
            ('e8', 'g8'),
            ('e8', 'c8'),
        ]
        if piece is None:
            return False
        if (start, target) in castling_moves and piece.piece_type == PieceType.KING:
            if self.current_player.color == piece.color:
                if self.board.castling(start, target, self.move_history) is False:
                    return False
                castling_rooks = {
                    ('e1', 'g1'): ('h1', 'f1'),
                    ('e1', 'c1'): ('a1', 'd1'),
                    ('e8', 'g8'): ('h8', 'f8'),
                    ('e8', 'c8'): ('a8', 'd8'),
                }
                rook_start, rook_target = castling_rooks[(start, target)]
                move_castling = self.board.execute_castling(start, target, rook_start, rook_target)
                if move_castling:
                    self.move_history.append(Move(self.current_player, start, target, capture_piece, piece))
                    self.current_player = (
                        self.player_2 if self.current_player == self.player_1
                        else self.player_1
                    )
                    return True
                else:
                    return False
            else:
                return False

        if self.current_player.color == piece.color:
            promotion_ranks = {
                Color.WHITE: '8',
                Color.BLACK: '1'
            }
            is_promotion = (
                    piece.piece_type is PieceType.PAWN
                    and target[1] == promotion_ranks[piece.color]
            )
            if is_promotion and promotion_piece_type not in (
                PieceType.QUEEN,
                PieceType.ROOK,
                PieceType.BISHOP,
                PieceType.KNIGHT
                ):
                    return False

            is_en_passant = self.board.en_passant(
                start, target, piece.color, self.move_history
            )
            if is_en_passant:
                captured_position = target[0] + start[1]
                capture_piece = self.board.get_cell(captured_position)

            result = self.board.make_move(
                start,
                target,
                target if is_en_passant else None
            )
            if result:
                if is_promotion:
                    pawn_promotion = self.board.pawn_change(target, promotion_piece_type)
                self.move_history.append(
                    Move(self.current_player, start, target, capture_piece, piece, is_en_passant)
                )
                self.current_player = (
                self.player_2 if self.current_player == self.player_1
                    else self.player_1
                )
                return True
            else:
                return False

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
                if last_move.is_en_passant:
                    captured_position = last_move.move_to[0] + last_move.move_from[1]
                    self.board.set_cell(captured_position, last_move.capture_piece)
                    last_move.capture_piece.position = captured_position
                else:
                    self.board.set_cell(last_move.move_to, last_move.capture_piece)
                    last_move.capture_piece.position = last_move.move_to
            self.current_player = last_move.player
            return True










