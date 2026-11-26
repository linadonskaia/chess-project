from chess_engine import (
    Board, Piece, Color, PieceType, Player, Game, Move
)

def test_legal_move_cannot_expose_own_king():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e2", Piece(Color.WHITE, PieceType.ROOK, "e2"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.ROOK, "e8"))
    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))

    assert "d2" not in board.legal_move("e2")

def test_king_cannot_move_into_rook_attack():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("f8", Piece(Color.BLACK, PieceType.ROOK, "f8"))
    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))

    assert "f1" not in board.legal_move("e1")

def test_legal_move_allows_safe_rook_move():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e2", Piece(Color.WHITE, PieceType.ROOK, "e2"))
    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))

    assert "d2" in board.legal_move("e2")

def test_legal_move_restores_board_after_check():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    king = Piece(Color.WHITE, PieceType.KING, "e1")
    rook = Piece(Color.WHITE, PieceType.ROOK, "e2")
    enemy_rook = Piece(Color.BLACK, PieceType.ROOK, "e8")
    enemy_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", king)
    board.set_cell("e2", rook)
    board.set_cell("e8", enemy_rook)
    board.set_cell("a8", enemy_king)

    board.legal_move("e2")

    assert board.get_cell("e1") is king
    assert board.get_cell("e2") is rook
    assert board.get_cell("e8") is enemy_rook
    assert board.get_cell("a8") is enemy_king
    assert rook.position == "e2"

def test_legal_move_restores_captured_piece_after_check():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    king = Piece(Color.WHITE, PieceType.KING, "e1")
    rook = Piece(Color.WHITE, PieceType.ROOK, "e2")
    enemy_piece = Piece(Color.BLACK, PieceType.KNIGHT, "d2")
    enemy_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", king)
    board.set_cell("e2", rook)
    board.set_cell("d2", enemy_piece)
    board.set_cell("a8", enemy_king)

    board.legal_move("e2")

    assert board.get_cell("d2") is enemy_piece
    assert enemy_piece.position == "d2"
    assert board.get_cell("e2") is rook
    assert rook.position == "e2"

def test_legal_move_king_can_escape_check():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    king = Piece(Color.WHITE, PieceType.KING, "e1")
    enemy_rook = Piece(Color.BLACK, PieceType.ROOK, "e8")
    enemy_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", king)
    board.set_cell("e8", enemy_rook)
    board.set_cell("a8", enemy_king)

    legal_moves = board.legal_move("e1")

    assert "f1" in legal_moves
    assert "e2" not in legal_moves

def test_legal_move_king_escapes_double_check():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    king = Piece(Color.WHITE, PieceType.KING, "e1")
    enemy_rook = Piece(Color.BLACK, PieceType.ROOK, "e8")
    enemy_bishop = Piece(Color.BLACK, PieceType.BISHOP, "b4")
    enemy_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", king)
    board.set_cell("e8", enemy_rook)
    board.set_cell("b4", enemy_bishop)
    board.set_cell("a8", enemy_king)

    legal_moves = board.legal_move("e1")

    assert "f1" in legal_moves
    assert "e2" not in legal_moves

def test_legal_move_cannot_block_only_one_check_in_double_check():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("h2", Piece(Color.WHITE, PieceType.ROOK, "h2"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.ROOK, "e8"))
    board.set_cell("b4", Piece(Color.BLACK, PieceType.BISHOP, "b4"))
    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))


    assert board.is_in_check(Color.WHITE) is True
    assert "e2" in board.rook_move("h2")
    assert "e1" in board.bishop_move("b4")
    assert "e2" not in board.legal_move("h2")


def test_legal_move_cannot_capture_piece_and_expose_own_king():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    king = Piece(Color.WHITE, PieceType.KING, "e1")
    white_rook = Piece(Color.WHITE, PieceType.ROOK, "e2")
    black_knight = Piece(Color.BLACK, PieceType.KNIGHT, "d2")
    black_rook = Piece(Color.BLACK, PieceType.ROOK, "e8")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", king)
    board.set_cell("e2", white_rook)
    board.set_cell("d2", black_knight)
    board.set_cell("e8", black_rook)
    board.set_cell("a8", black_king)

    assert "d2" not in board.legal_move("e2")



def test_legal_move_allows_capturing_piece_giving_check():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    white_rook = Piece(Color.WHITE, PieceType.ROOK, "b1")
    black_bishop = Piece(Color.BLACK, PieceType.BISHOP, "b4")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", white_king)
    board.set_cell("b1", white_rook)
    board.set_cell("b4", black_bishop)
    board.set_cell("a8", black_king)

    assert board.is_in_check(Color.WHITE) is True
    assert "b4" in board.legal_move("b1")


def test_king_cannot_capture_piece_protected_by_enemy_rook():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    black_knight = Piece(Color.BLACK, PieceType.KNIGHT, "e2")
    black_rook = Piece(Color.BLACK, PieceType.ROOK, "e8")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", white_king)
    board.set_cell("e2", black_knight)
    board.set_cell("e8", black_rook)
    board.set_cell("a8", black_king)

    assert "e2" not in board.legal_move("e1")


def test_king_cannot_capture_piece_protected_by_enemy_bishop():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e4")
    black_knight = Piece(Color.BLACK, PieceType.KNIGHT, "e5")
    black_bishop = Piece(Color.BLACK, PieceType.BISHOP, "b8")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e4", white_king)
    board.set_cell("e5", black_knight)
    board.set_cell("b8", black_bishop)
    board.set_cell("a8", black_king)

    assert "e5" not in board.legal_move("e4")


def test_king_can_capture_undefended_enemy_piece():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e4")
    black_knight = Piece(Color.BLACK, PieceType.KNIGHT, "e5")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e4", white_king)
    board.set_cell("e5", black_knight)
    board.set_cell("a8", black_king)

    assert "e5" in board.legal_move("e4")


def test_king_cannot_capture_piece_protected_by_enemy_knight():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e4")
    black_pawn = Piece(Color.BLACK, PieceType.PAWN, "e5")
    black_knight = Piece(Color.BLACK, PieceType.KNIGHT, "g6")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e4", white_king)
    board.set_cell("e5", black_pawn)
    board.set_cell("g6", black_knight)
    board.set_cell("a8", black_king)

    assert "e5" not in board.legal_move("e4")


def test_king_cannot_capture_piece_protected_by_enemy_pawn():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e4")
    black_pawn = Piece(Color.BLACK, PieceType.PAWN, "e5")
    black_pawn_protector = Piece(Color.BLACK, PieceType.PAWN, "d6")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e4", white_king)
    board.set_cell("e5", black_pawn)
    board.set_cell("d6", black_pawn_protector)
    board.set_cell("a8", black_king)

    assert "e5" not in board.legal_move("e4")


def test_legal_move_preserves_piece_positions():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    white_rook = Piece(Color.WHITE, PieceType.ROOK, "e2")
    black_rook = Piece(Color.BLACK, PieceType.ROOK, "e8")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", white_king)
    board.set_cell("e2", white_rook)
    board.set_cell("e8", black_rook)
    board.set_cell("a8", black_king)

    board.legal_move("e2")

    assert white_king.position == "e1"
    assert white_rook.position == "e2"
    assert black_rook.position == "e8"
    assert black_king.position == "a8"


def test_legal_move_preserves_full_board_after_checking_capture():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    white_rook = Piece(Color.WHITE, PieceType.ROOK, "e2")
    black_knight = Piece(Color.BLACK, PieceType.KNIGHT, "d2")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", white_king)
    board.set_cell("e2", white_rook)
    board.set_cell("d2", black_knight)
    board.set_cell("a8", black_king)

    original_matrix = [row[:] for row in board.matrix]
    original_positions = {
        id(piece): piece.position
        for row in board.matrix
        for piece in row
        if piece is not None
    }

    board.legal_move("e2")

    for x in range(8):
        for y in range(8):
            assert board.matrix[x][y] is original_matrix[x][y]

    for row in board.matrix:
        for piece in row:
            if piece is not None:
                assert piece.position == original_positions[id(piece)]




def test_legal_move_preserves_piece_positions():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    white_rook = Piece(Color.WHITE, PieceType.ROOK, "e2")
    black_rook = Piece(Color.BLACK, PieceType.ROOK, "e8")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", white_king)
    board.set_cell("e2", white_rook)
    board.set_cell("e8", black_rook)
    board.set_cell("a8", black_king)

    board.legal_move("e2")

    assert white_king.position == "e1"
    assert white_rook.position == "e2"
    assert black_rook.position == "e8"
    assert black_king.position == "a8"


def test_legal_move_preserves_full_board_after_checking_capture():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    white_rook = Piece(Color.WHITE, PieceType.ROOK, "e2")
    black_knight = Piece(Color.BLACK, PieceType.KNIGHT, "d2")
    black_king = Piece(Color.BLACK, PieceType.KING, "a8")

    board.set_cell("e1", white_king)
    board.set_cell("e2", white_rook)
    board.set_cell("d2", black_knight)
    board.set_cell("a8", black_king)

    original_matrix = [row[:] for row in board.matrix]
    original_positions = {
        id(piece): piece.position
        for row in board.matrix
        for piece in row
        if piece is not None
    }

    board.legal_move("e2")

    for x in range(8):
        for y in range(8):
            assert board.matrix[x][y] is original_matrix[x][y]

    for row in board.matrix:
        for piece in row:
            if piece is not None:
                assert piece.position == original_positions[id(piece)]

def test_legal_move_returns_false_for_empty_cell():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    result = board.legal_move(("e", 5))

    assert result is False


def test_game_rejects_opponent_piece():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    black_rook = Piece(Color.BLACK, PieceType.ROOK, ("a", 8))
    board.set_cell(("a", 8), black_rook)

    result = game.make_move(("a", 8), ("b", 8))

    assert result is False
    assert game.current_player == player_1
    assert board.get_cell(("a", 8)) == black_rook
    assert board.get_cell(("b", 8)) is None
    assert game.move_history == []



def test_game_switches_player_after_white_move():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)

    result = game.make_move("a1", "a2")

    assert result is True
    assert game.current_player == player_2
    assert board.get_cell(("a", 2)) == white_rook
    assert board.get_cell(("a", 1)) is None
    assert len(game.move_history) == 1


def test_game_switches_player_after_both_moves():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))
    black_rook = Piece(Color.BLACK, PieceType.ROOK, ("h", 8))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)
    board.set_cell(("h", 8), black_rook)

    white_result = game.make_move("a1", "a2")

    assert white_result is True
    assert game.current_player == player_2

    black_result = game.make_move("h8", "h7")

    assert black_result is True
    assert game.current_player == player_1
    assert board.get_cell(("a", 2)) == white_rook
    assert board.get_cell(("h", 7)) == black_rook
    assert len(game.move_history) == 2


def test_game_does_not_switch_player_after_invalid_move():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)

    result = game.make_move("a1", "b2")

    assert result is False
    assert game.current_player == player_1
    assert board.get_cell(("a", 1)) == white_rook
    assert board.get_cell(("b", 2)) is None
    assert game.move_history == []


def test_game_does_not_switch_player_when_start_cell_is_empty():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    result = game.make_move("a1", "a2")

    assert result is False
    assert game.current_player == player_1
    assert board.get_cell(("a", 1)) is None
    assert board.get_cell(("a", 2)) is None
    assert game.move_history == []


def test_game_records_captured_piece():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))
    black_pawn = Piece(Color.BLACK, PieceType.PAWN, ("a", 2))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)
    board.set_cell(("a", 2), black_pawn)

    result = game.make_move("a1", "a2")

    assert result is True
    assert game.current_player == player_2
    assert board.get_cell(("a", 2)) == white_rook
    assert board.get_cell(("a", 1)) is None
    assert len(game.move_history) == 1

    recorded_move = game.move_history[0]
    assert recorded_move.player == player_1
    assert recorded_move.move_from == "a1"
    assert recorded_move.move_to == "a2"
    assert recorded_move.capture_piece == black_pawn
    assert recorded_move.piece == white_rook


def test_game_rejects_capturing_own_piece():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))
    white_pawn = Piece(Color.WHITE, PieceType.PAWN, ("a", 2))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)
    board.set_cell(("a", 2), white_pawn)

    result = game.make_move("a1", "a2")

    assert result is False
    assert game.current_player == player_1
    assert board.get_cell(("a", 1)) == white_rook
    assert board.get_cell(("a", 2)) == white_pawn
    assert game.move_history == []


def test_game_preserves_captured_piece_data_in_history():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))
    black_pawn = Piece(Color.BLACK, PieceType.PAWN, ("a", 2))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)
    board.set_cell(("a", 2), black_pawn)

    result = game.make_move("a1", "a2")

    assert result is True
    assert board.get_cell(("a", 2)) == white_rook
    assert board.get_cell(("a", 1)) is None

    recorded_move = game.move_history[0]
    assert recorded_move.capture_piece is black_pawn
    assert recorded_move.capture_piece.color == Color.BLACK
    assert recorded_move.capture_piece.piece_type == PieceType.PAWN
    assert recorded_move.capture_piece.position == ("a", 2)


def test_game_does_not_record_invalid_capture():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))
    black_pawn = Piece(Color.BLACK, PieceType.PAWN, ("b", 2))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)
    board.set_cell(("b", 2), black_pawn)

    result = game.make_move("a1", "b2")

    assert result is False
    assert game.current_player == player_1
    assert board.get_cell(("a", 1)) is white_rook
    assert board.get_cell(("b", 2)) is black_pawn
    assert game.move_history == []


def test_game_records_normal_move_details():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)

    result = game.make_move("a1", "a2")

    assert result is True
    assert len(game.move_history) == 1

    recorded_move = game.move_history[0]
    assert recorded_move.player == player_1
    assert recorded_move.move_from == "a1"
    assert recorded_move.move_to == "a2"
    assert recorded_move.piece is white_rook
    assert recorded_move.capture_piece is None


def test_game_undo_normal_move():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)

    result = game.make_move("a1", "a2")
    assert result is True
    assert game.current_player == player_2

    undo_result = game.undo_move()

    assert undo_result is True
    assert board.get_cell(("a", 1)) is white_rook
    assert board.get_cell(("a", 2)) is None
    assert white_rook.position == "a1"
    assert game.current_player == player_1
    assert game.move_history == []


def test_game_undo_capture():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))
    black_pawn = Piece(Color.BLACK, PieceType.PAWN, ("a", 2))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)
    board.set_cell(("a", 2), black_pawn)

    result = game.make_move("a1", "a2")
    assert result is True

    undo_result = game.undo_move()

    assert undo_result is True
    assert board.get_cell(("a", 1)) is white_rook
    assert board.get_cell(("a", 2)) is black_pawn
    assert white_rook.position == "a1"
    assert black_pawn.position == "a2"
    assert game.current_player == player_1
    assert game.move_history == []


def test_game_undo_when_history_is_empty():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    result = game.undo_move()

    assert result is False
    assert game.current_player == player_1
    assert game.move_history == []


def test_game_undo_only_last_of_two_moves():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))
    black_rook = Piece(Color.BLACK, PieceType.ROOK, ("h", 8))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)
    board.set_cell(("h", 8), black_rook)

    assert game.make_move("a1", "a2") is True
    assert game.make_move("h8", "h7") is True
    assert len(game.move_history) == 2

    result = game.undo_move()

    assert result is True
    assert board.get_cell(("a", 2)) is white_rook
    assert board.get_cell(("h", 8)) is black_rook
    assert board.get_cell(("h", 7)) is None
    assert game.current_player == player_2
    assert len(game.move_history) == 1
    assert game.move_history[0].piece is white_rook


def test_game_undo_two_moves_in_sequence():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))
    black_rook = Piece(Color.BLACK, PieceType.ROOK, ("h", 8))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)
    board.set_cell(("h", 8), black_rook)

    assert game.make_move("a1", "a2") is True
    assert game.make_move("h8", "h7") is True

    assert game.undo_move() is True
    assert game.current_player == player_2
    assert game.undo_move() is True

    assert board.get_cell(("a", 1)) is white_rook
    assert board.get_cell(("a", 2)) is None
    assert board.get_cell(("h", 8)) is black_rook
    assert board.get_cell(("h", 7)) is None
    assert white_rook.position == "a1"
    assert black_rook.position == "h8"
    assert game.current_player == player_1
    assert game.move_history == []


def test_game_can_move_again_after_undo():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)

    assert game.make_move("a1", "a2") is True
    assert game.undo_move() is True

    assert game.current_player == player_1
    assert board.get_cell(("a", 1)) is white_rook

    assert game.make_move("a1", "a3") is True
    assert game.current_player == player_2
    assert board.get_cell(("a", 3)) is white_rook
    assert board.get_cell(("a", 1)) is None
    assert len(game.move_history) == 1


def test_game_can_undo_again_after_new_move():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)

    assert game.make_move("a1", "a2") is True
    assert game.undo_move() is True
    assert game.make_move("a1", "a3") is True
    assert game.undo_move() is True

    assert board.get_cell(("a", 1)) is white_rook
    assert board.get_cell(("a", 2)) is None
    assert board.get_cell(("a", 3)) is None
    assert white_rook.position == "a1"
    assert game.current_player == player_1
    assert game.move_history == []


def test_game_undo_returns_false_after_all_moves_are_undone():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, ("e", 1))
    black_king = Piece(Color.BLACK, PieceType.KING, ("e", 8))
    white_rook = Piece(Color.WHITE, PieceType.ROOK, ("a", 1))
    black_rook = Piece(Color.BLACK, PieceType.ROOK, ("h", 8))

    board.set_cell(("e", 1), white_king)
    board.set_cell(("e", 8), black_king)
    board.set_cell(("a", 1), white_rook)
    board.set_cell(("h", 8), black_rook)

    assert game.make_move("a1", "a2") is True
    assert game.make_move("h8", "h7") is True
    assert game.undo_move() is True
    assert game.undo_move() is True

    result = game.undo_move()

    assert result is False
    assert game.current_player == player_1
    assert board.get_cell(("a", 1)) is white_rook
    assert board.get_cell(("h", 8)) is black_rook
    assert game.move_history == []

def test_set_start_position_places_all_pieces_correctly():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_start_position()

    assert sum(
        piece is not None
        for row in board.matrix
        for piece in row
    ) == 32

    for coordinate, piece_type in {
        "a1": PieceType.ROOK,
        "b1": PieceType.KNIGHT,
        "c1": PieceType.BISHOP,
        "d1": PieceType.QUEEN,
        "e1": PieceType.KING,
        "f1": PieceType.BISHOP,
        "g1": PieceType.KNIGHT,
        "h1": PieceType.ROOK,
    }.items():
        piece = board.get_cell(coordinate)
        assert piece.piece_type == piece_type
        assert piece.color == Color.WHITE

    for coordinate, piece_type in {
        "a8": PieceType.ROOK,
        "b8": PieceType.KNIGHT,
        "c8": PieceType.BISHOP,
        "d8": PieceType.QUEEN,
        "e8": PieceType.KING,
        "f8": PieceType.BISHOP,
        "g8": PieceType.KNIGHT,
        "h8": PieceType.ROOK,
    }.items():
        piece = board.get_cell(coordinate)
        assert piece.piece_type == piece_type
        assert piece.color == Color.BLACK

    for file in "abcdefgh":
        assert board.get_cell(f"{file}2").piece_type == PieceType.PAWN
        assert board.get_cell(f"{file}2").color == Color.WHITE
        assert board.get_cell(f"{file}7").piece_type == PieceType.PAWN
        assert board.get_cell(f"{file}7").color == Color.BLACK

    for rank in "3456":
        for file in "abcdefgh":
            assert board.get_cell(f"{file}{rank}") is None

def test_check_coordinates():
    board = Board()

    assert board.check_coordinates("a1") is True
    assert board.check_coordinates("e4") is True
    assert board.check_coordinates("h8") is True

    assert board.check_coordinates("a0") is False
    assert board.check_coordinates("i4") is False
    assert board.check_coordinates("e9") is False

def test_gen_coordinate():
    board = Board()

    assert board.gen_coordinate(0, 0) == "a1"
    assert board.gen_coordinate(7, 7) == "h8"
    assert board.gen_coordinate(3, 4) == "d5"
    assert board.gen_coordinate(4, 3) == "e4"

def test_get_cell_and_set_cell():
    board = Board()

    board.set_cell("d4", None)
    assert board.get_cell("d4") is None

    piece = Piece(Color.WHITE, PieceType.KNIGHT, "c3")
    board.set_cell("c3", piece)

    assert board.get_cell("c3") is piece
    assert board.get_cell("b1").piece_type == PieceType.KNIGHT

def test_pawn_move():
    board = Board()

    # White pawn on its starting square
    assert set(board.pawn_move("e2")) == {"e3", "e4"}

    # Black pawn on its starting square
    assert set(board.pawn_move("d7")) == {"d5", "d6"}

    # Pawn away from its starting square moves one square
    board.set_cell("e2", None)
    board.set_cell("e4", Piece(Color.WHITE, PieceType.PAWN, "e4"))
    assert board.pawn_move("e4") == ["e5"]

    # A piece directly ahead blocks the pawn
    board.set_cell("e5", Piece(Color.BLACK, PieceType.KNIGHT, "e5"))
    assert board.pawn_move("e4") == []

def test_pawn_attack():
    board = Board()

    board.set_cell("e4", Piece(Color.WHITE, PieceType.PAWN, "e4"))
    assert set(board.pawn_attack("e4")) == {"d5", "f5"}

    board.set_cell("e5", Piece(Color.BLACK, PieceType.PAWN, "e5"))
    assert set(board.pawn_attack("e5")) == {"d4", "f4"}

    board.set_cell("a4", Piece(Color.WHITE, PieceType.PAWN, "a4"))
    assert board.pawn_attack("a4") == ["b5"]

    board.set_cell("h5", Piece(Color.BLACK, PieceType.PAWN, "h5"))
    assert board.pawn_attack("h5") == ["g4"]

def test_knight_move():
    board = Board()

    # Knight in the center of the board
    board.set_cell("d4", Piece(Color.WHITE, PieceType.KNIGHT, "d4"))
    board.set_cell("c2", None)
    board.set_cell("e2", None)

    assert set(board.knight_move("d4")) == {
        "b3", "b5", "c2", "c6", "e2", "e6", "f3", "f5"
    }

    # Knight near the edge has fewer possible moves
    board.set_cell("a1", Piece(Color.WHITE, PieceType.KNIGHT, "a1"))
    assert set(board.knight_move("a1")) == {"b3", "c2"}

    # Knight cannot move onto a square occupied by a friendly piece
    board.set_cell("c2", Piece(Color.WHITE, PieceType.PAWN, "c2"))
    assert "c2" not in board.knight_move("a1")

    # Knight can capture an enemy piece
    board.set_cell("b3", Piece(Color.BLACK, PieceType.PAWN, "b3"))
    assert "b3" in board.knight_move("a1")

def test_rook_move():
    board = Board()

    # Clear the board to isolate rook movement
    board.matrix = [[None for _ in range(8)] for _ in range(8)]
    board.set_cell("d4", Piece(Color.WHITE, PieceType.ROOK, "d4"))

    assert set(board.rook_move("d4")) == {
        "d1", "d2", "d3", "d5", "d6", "d7", "d8",
        "a4", "b4", "c4", "e4", "f4", "g4", "h4"
    }

    # Friendly piece blocks the rook and cannot be captured
    board.set_cell("d6", Piece(Color.WHITE, PieceType.PAWN, "d6"))
    assert "d6" not in board.rook_move("d4")
    assert "d7" not in board.rook_move("d4")

    # Enemy piece can be captured, but blocks squares beyond it
    board.set_cell("b4", Piece(Color.BLACK, PieceType.KNIGHT, "b4"))
    assert "b4" in board.rook_move("d4")
    assert "a4" not in board.rook_move("d4")

def test_bishop_move():
    board = Board()

    # Очищаем доску и ставим слона в центр
    board.matrix = [[None for _ in range(8)] for _ in range(8)]
    board.set_cell("d4", Piece(Color.WHITE, PieceType.BISHOP, "d4"))

    assert set(board.bishop_move("d4")) == {
        "a1", "b2", "c3",
        "e5", "f6", "g7", "h8",
        "a7", "b6", "c5",
        "e3", "f2", "g1"
    }

    # Своя фигура блокирует движение
    board.set_cell("f6", Piece(Color.WHITE, PieceType.PAWN, "f6"))
    assert "f6" not in board.bishop_move("d4")
    assert "g7" not in board.bishop_move("d4")

    # Чужую фигуру можно взять, но за ней ходить нельзя
    board.set_cell("b6", Piece(Color.BLACK, PieceType.KNIGHT, "b6"))
    assert "b6" in board.bishop_move("d4")
    assert "a7" not in board.bishop_move("d4")

def test_queen_move():
    board = Board()

    board.matrix = [[None for _ in range(8)] for _ in range(8)]
    board.set_cell("d4", Piece(Color.WHITE, PieceType.QUEEN, "d4"))

    expected = {
        # По вертикали и горизонтали
        "d1", "d2", "d3", "d5", "d6", "d7", "d8",
        "a4", "b4", "c4", "e4", "f4", "g4", "h4",

        # По диагоналям
        "a1", "b2", "c3",
        "e5", "f6", "g7", "h8",
        "a7", "b6", "c5",
        "e3", "f2", "g1"
    }

    assert set(board.queen_move("d4")) == expected

    # Своя фигура блокирует направление
    board.set_cell("d6", Piece(Color.WHITE, PieceType.PAWN, "d6"))
    assert "d6" not in board.queen_move("d4")
    assert "d7" not in board.queen_move("d4")

    # Чужую фигуру можно взять, но нельзя пройти сквозь неё
    board.set_cell("b4", Piece(Color.BLACK, PieceType.KNIGHT, "b4"))
    assert "b4" in board.queen_move("d4")
    assert "a4" not in board.queen_move("d4")

def test_king_move():
    board = Board()

    board.matrix = [[None for _ in range(8)] for _ in range(8)]
    board.set_cell("d4", Piece(Color.WHITE, PieceType.KING, "d4"))

    expected = {
        "c3", "c4", "c5",
        "d3",        "d5",
        "e3", "e4", "e5"
    }

    assert set(board.king_move("d4")) == expected

    # Свою фигуру нельзя взять
    board.set_cell("d5", Piece(Color.WHITE, PieceType.PAWN, "d5"))
    assert "d5" not in board.king_move("d4")

    # Чужую фигуру можно взять
    board.set_cell("e4", Piece(Color.BLACK, PieceType.PAWN, "e4"))
    assert "e4" in board.king_move("d4")

    # Проверяем угловую позицию: за пределы доски ходить нельзя
    board.set_cell("d4", None)
    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))

    assert set(board.king_move("a1")) == {"a2", "b1", "b2"}

def test_possible_move():
    board = Board()

    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("d4", Piece(Color.WHITE, PieceType.ROOK, "d4"))
    assert set(board.possible_move("d4")) == {
        "d1", "d2", "d3", "d5", "d6", "d7", "d8",
        "a4", "b4", "c4", "e4", "f4", "g4", "h4"
    }

    board.set_cell("d4", None)
    board.set_cell("e4", Piece(Color.WHITE, PieceType.KNIGHT, "e4"))
    assert set(board.possible_move("e4")) == {
        "c3", "c5", "d2", "d6", "f2", "f6", "g3", "g5"
    }

    # Пустая клетка не должна давать список ходов
    board.set_cell("e4", None)
    assert not board.possible_move("e4")

def test_attacked_positions_for_knight():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("d4", Piece(Color.WHITE, PieceType.KNIGHT, "d4"))

    attacked = board.attacked_positions("d4")

    assert set(attacked) == {
        "b3", "b5", "c2", "c6",
        "e2", "e6", "f3", "f5"
    }

def test_attacked_positions_for_empty_cell():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    assert board.attacked_positions("d4") == []

def test_is_in_check_when_bishop_attacks_king():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))
    board.set_cell("b2", Piece(Color.BLACK, PieceType.BISHOP, "b2"))
    board.set_cell("e5", Piece(Color.WHITE, PieceType.KING, "e5"))

    assert board.is_in_check(Color.WHITE) is True
    assert board.is_in_check(Color.BLACK) is False

def test_is_in_check_when_king_is_not_attacked():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))
    board.set_cell("h8", Piece(Color.BLACK, PieceType.KING, "h8"))

    assert board.is_in_check(Color.WHITE) is False
    assert board.is_in_check(Color.BLACK) is False

def test_is_in_check_when_pawn_attacks_king():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e4", Piece(Color.WHITE, PieceType.KING, "e4"))
    board.set_cell("d5", Piece(Color.BLACK, PieceType.PAWN, "d5"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    assert board.is_in_check(Color.WHITE) is True
    assert board.is_in_check(Color.BLACK) is False

def test_is_in_check_when_queen_attacks_king():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))
    board.set_cell("e5", Piece(Color.BLACK, PieceType.QUEEN, "e5"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    assert board.is_in_check(Color.WHITE) is True
    assert board.is_in_check(Color.BLACK) is False

def test_is_in_check_when_rook_attacks_king_horizontally():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))
    board.set_cell("h1", Piece(Color.BLACK, PieceType.ROOK, "h1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    assert board.is_in_check(Color.WHITE) is True
    assert board.is_in_check(Color.BLACK) is False

def test_is_in_check_when_rook_attack_is_blocked():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))
    board.set_cell("d1", Piece(Color.WHITE, PieceType.PAWN, "d1"))
    board.set_cell("h1", Piece(Color.BLACK, PieceType.ROOK, "h1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    assert board.is_in_check(Color.WHITE) is False
    assert board.is_in_check(Color.BLACK) is False

def test_is_in_check_when_enemy_piece_blocks_rook_attack():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))
    board.set_cell("d1", Piece(Color.BLACK, PieceType.PAWN, "d1"))
    board.set_cell("h1", Piece(Color.BLACK, PieceType.ROOK, "h1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    assert board.is_in_check(Color.WHITE) is False
    assert board.is_in_check(Color.BLACK) is False

def test_is_in_check_when_knight_attacks_king():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e4", Piece(Color.WHITE, PieceType.KING, "e4"))
    board.set_cell("f6", Piece(Color.BLACK, PieceType.KNIGHT, "f6"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    assert board.is_in_check(Color.WHITE) is True
    assert board.is_in_check(Color.BLACK) is False

def test_is_in_check_does_not_count_own_rook_as_attacker():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))
    board.set_cell("h1", Piece(Color.WHITE, PieceType.ROOK, "h1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    assert board.is_in_check(Color.WHITE) is False
    assert board.is_in_check(Color.BLACK) is False

def test_is_in_check_does_not_change_board():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))
    board.set_cell("h1", Piece(Color.BLACK, PieceType.ROOK, "h1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    original_board = [row[:] for row in board.matrix]

    board.is_in_check(Color.WHITE)

    assert board.matrix == original_board

def test_attacked_positions_for_knight_ignores_intervening_pieces():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("d4", Piece(Color.WHITE, PieceType.KNIGHT, "d4"))
    board.set_cell("d5", Piece(Color.WHITE, PieceType.PAWN, "d5"))
    board.set_cell("e5", Piece(Color.BLACK, PieceType.PAWN, "e5"))

    attacked = board.attacked_positions("d4")

    assert "e6" in attacked
    assert "f5" in attacked


def test_attacked_positions_for_rook_includes_own_piece_square():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.ROOK, "a1"))
    board.set_cell("a3", Piece(Color.WHITE, PieceType.PAWN, "a3"))

    attacked = board.attacked_positions("a1")

    assert "a2" in attacked
    assert "a3" in attacked
    assert "a4" not in attacked


def test_attacked_positions_for_bishop_includes_own_piece_square():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("c1", Piece(Color.WHITE, PieceType.BISHOP, "c1"))
    board.set_cell("e3", Piece(Color.WHITE, PieceType.PAWN, "e3"))

    attacked = board.attacked_positions("c1")

    assert "d2" in attacked
    assert "e3" in attacked
    assert "f4" not in attacked



def test_attacked_positions_for_queen_includes_own_piece_square():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("c1", Piece(Color.WHITE, PieceType.QUEEN, "c1"))
    board.set_cell("c3", Piece(Color.WHITE, PieceType.PAWN, "c3"))

    attacked = board.attacked_positions("c1")

    assert "c2" in attacked
    assert "c3" in attacked
    assert "c4" not in attacked
    assert "d2" in attacked

def test_attacked_positions_for_king_includes_own_piece_square():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("c1", Piece(Color.WHITE, PieceType.KING, "c1"))
    board.set_cell("c2", Piece(Color.WHITE, PieceType.PAWN, "c2"))

    attacked = board.attacked_positions("c1")

    assert "c2" in attacked
    assert "d1" in attacked
    assert "b1" in attacked
    assert "d2" in attacked
    assert "b2" in attacked

def test_king_attack_from_corner():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))

    attacked = board.king_attack("a1")

    assert len(attacked) == 3
    assert set(attacked) == {"a2", "b1", "b2"}

def test_king_attack_from_opposite_corner():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("h8", Piece(Color.WHITE, PieceType.KING, "h8"))

    attacked = board.king_attack("h8")

    assert len(attacked) == 3
    assert set(attacked) == {"g8", "g7", "h7"}

def test_king_attack_from_center():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("d4", Piece(Color.WHITE, PieceType.KING, "d4"))

    attacked = board.king_attack("d4")

    assert len(attacked) == 8

def test_king_attack_from_edge():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("d1", Piece(Color.WHITE, PieceType.KING, "d1"))

    attacked = board.king_attack("d1")

    assert len(attacked) == 5
    assert set(attacked) == {"c1", "e1", "c2", "d2", "e2"}

def test_king_attack_returns_unique_positions():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("d4", Piece(Color.WHITE, PieceType.KING, "d4"))

    attacked = board.king_attack("d4")

    assert len(attacked) == len(set(attacked))

def test_king_attack_from_corner_stays_on_board():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a1", Piece(Color.WHITE, PieceType.KING, "a1"))

    attacked = board.king_attack("a1")

    assert all(board.check_coordinates(pos) for pos in attacked)


def test_king_attack_from_top_left_corner_stays_on_board():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.WHITE, PieceType.KING, "a8"))

    attacked = board.king_attack("a8")

    assert len(attacked) == 3
    assert set(attacked) == {"a7", "b7", "b8"}
    assert all(board.check_coordinates(pos) for pos in attacked)


def test_king_attack_includes_occupied_neighbor():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("d4", Piece(Color.WHITE, PieceType.KING, "d4"))
    board.set_cell("d5", Piece(Color.WHITE, PieceType.PAWN, "d5"))

    attacked = board.king_attack("d4")

    assert "d5" in attacked
    assert len(attacked) == 8
def test_attacked_positions_for_king_returns_eight_neighbor_squares():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("d4", Piece(Color.WHITE, PieceType.KING, "d4"))

    attacked = board.attacked_positions("d4")

    assert len(attacked) == 8
    assert set(attacked) == {
        "c3", "d3", "e3",
        "c4",       "e4",
        "c5", "d5", "e5"
    }
def test_attacked_positions_for_king_includes_own_occupied_neighbor():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("d4", Piece(Color.WHITE, PieceType.KING, "d4"))
    board.set_cell("d5", Piece(Color.WHITE, PieceType.PAWN, "d5"))

    attacked = board.attacked_positions("d4")

    assert "d5" in attacked
    assert len(attacked) == 8

import pytest

@pytest.mark.parametrize(
    "king_color, enemy_piece_type, enemy_position, expected",
    [
        (Color.BLACK, PieceType.ROOK, "e1", True),
        (Color.BLACK, PieceType.BISHOP, "b7", True),
        (Color.BLACK, PieceType.QUEEN, "e1", True),
        (Color.BLACK, PieceType.KNIGHT, "f6", True),
        (Color.BLACK, PieceType.PAWN, "d3", True),
    ],
)
def test_is_in_check_for_different_attacking_pieces(
    king_color, enemy_piece_type, enemy_position, expected
):
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    king_position = "e4"
    enemy_color = Color.WHITE if king_color == Color.BLACK else Color.BLACK

    board.set_cell(king_position, Piece(king_color, PieceType.KING, king_position))
    board.set_cell(
        enemy_position,
        Piece(enemy_color, enemy_piece_type, enemy_position),
    )

    print(
        "Проверка:",
        enemy_position,
        board.attacked_positions(enemy_position),
        "Король:", king_position
    )


    assert board.is_in_check(king_color) is expected

@pytest.mark.parametrize(
    "first_type, first_position, second_type, second_position",
    [
        (PieceType.ROOK, "e1", PieceType.KNIGHT, "f6"),
        (PieceType.BISHOP, "b7", PieceType.ROOK, "e1"),
        (PieceType.QUEEN, "e1", PieceType.BISHOP, "b7"),
    ],
)
def test_is_in_check_when_two_enemy_pieces_attack_king(
    first_type, first_position, second_type, second_position
):
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    king_position = "e4"
    board.set_cell(
        king_position,
        Piece(Color.BLACK, PieceType.KING, king_position),
    )
    board.set_cell(
        first_position,
        Piece(Color.WHITE, first_type, first_position),
    )
    board.set_cell(
        second_position,
        Piece(Color.WHITE, second_type, second_position),
    )

    assert board.is_in_check(Color.BLACK) is True

def test_is_in_check_when_rook_attack_is_blocked_by_own_piece():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e4", Piece(Color.BLACK, PieceType.KING, "e4"))
    board.set_cell("e1", Piece(Color.WHITE, PieceType.ROOK, "e1"))
    board.set_cell("e2", Piece(Color.WHITE, PieceType.PAWN, "e2"))

    assert board.is_in_check(Color.BLACK) is False

@pytest.mark.parametrize(
    "from_pos, to_pos, expected",
    [
        ("e2", "e3", True),
        ("e2", "e4", True),
        ("e2", "e5", False),
        ("e1", "e2", False),
    ],
)
def test_legal_move_edge_cases(from_pos, to_pos, expected):
    board = Board()
    board.set_start_position()

    result = board.legal_move(from_pos)

    assert (to_pos in result) is expected

def test_is_checkmate_when_king_has_no_legal_moves():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("b7", Piece(Color.WHITE, PieceType.QUEEN, "b7"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))
    print("a8:", board.get_cell("a8").color, board.get_cell("a8").piece_type)
    print("b7:", board.get_cell("b7").color, board.get_cell("b7").piece_type)
    print("c6:", board.get_cell("c6").color, board.get_cell("c6").piece_type)

    assert board.is_in_check(Color.BLACK) is True
    assert board.is_checkmate(Color.BLACK) is True


def test_is_not_checkmate_when_king_can_escape():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("a1", Piece(Color.WHITE, PieceType.ROOK, "a1"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))

    assert board.is_in_check(Color.BLACK) is True
    assert board.is_checkmate(Color.BLACK) is False


def test_is_not_checkmate_when_king_is_not_in_check():
    board = Board()

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))

    assert board.is_in_check(Color.BLACK) is False
    assert board.is_checkmate(Color.BLACK) is False

def test_is_not_checkmate_when_another_piece_can_capture_attacker():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("b1", Piece(Color.BLACK, PieceType.ROOK, "b1"))
    board.set_cell("a1", Piece(Color.WHITE, PieceType.ROOK, "a1"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))

    assert board.is_in_check(Color.BLACK) is True
    assert board.is_checkmate(Color.BLACK) is False

def test_is_not_checkmate_when_another_piece_blocks_check():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))
    board.set_cell("a7", Piece(Color.BLACK, PieceType.ROOK, "a7"))
    board.set_cell("e1", Piece(Color.WHITE, PieceType.ROOK, "e1"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))

    assert board.is_in_check(Color.BLACK) is True
    assert "e7" in board.legal_move("a7")
    assert board.is_checkmate(Color.BLACK) is False

def test_is_stalemate_when_king_has_no_legal_moves():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("c7", Piece(Color.WHITE, PieceType.QUEEN, "c7"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))

    assert board.is_in_check(Color.BLACK) is False
    assert board.legal_move("a8") == []
    assert board.is_stalemate(Color.BLACK) is True

def test_is_not_stalemate_when_another_piece_has_legal_moves():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("c7", Piece(Color.WHITE, PieceType.QUEEN, "c7"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))
    board.set_cell("h8", Piece(Color.BLACK, PieceType.ROOK, "h8"))

    assert board.is_in_check(Color.BLACK) is False
    assert board.legal_move("a8") == []
    assert board.legal_move("h8") != []
    assert board.is_stalemate(Color.BLACK) is False

def test_game_continues_when_black_has_legal_moves():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("c7", Piece(Color.WHITE, PieceType.QUEEN, "c7"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))
    board.set_cell("h8", Piece(Color.BLACK, PieceType.ROOK, "h8"))

    assert board.is_in_check(Color.BLACK) is False
    assert board.legal_move("h8") != []
    assert board.is_checkmate(Color.BLACK) is False
    assert board.is_stalemate(Color.BLACK) is False

def test_game_over_when_current_player_is_checkmated():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("b7", Piece(Color.WHITE, PieceType.QUEEN, "b7"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))

    game = Game(Player(Color.WHITE), Player(Color.BLACK), board)

    assert board.is_in_check(Color.BLACK) is True
    assert board.is_checkmate(Color.BLACK) is True

    assert game.is_game_over() is True

def test_game_over_when_current_player_is_stalemated():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("c7", Piece(Color.WHITE, PieceType.QUEEN, "c7"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))

    game = Game(Player(Color.WHITE), Player(Color.BLACK), board)

    assert board.is_in_check(Color.BLACK) is False
    assert board.is_stalemate(Color.BLACK) is True

    assert game.is_game_over() is True


def test_game_over_when_current_player_is_checkmated():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("b7", Piece(Color.WHITE, PieceType.QUEEN, "b7"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))

    white = Player(Color.WHITE)
    black = Player(Color.BLACK)
    game = Game(white, black, board)
    game.current_player = black

    assert board.is_in_check(Color.BLACK) is True
    assert board.is_checkmate(Color.BLACK) is True
    assert game.is_game_over() is True


def test_game_over_when_current_player_is_stalemated():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("c7", Piece(Color.WHITE, PieceType.QUEEN, "c7"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))

    white = Player(Color.WHITE)
    black = Player(Color.BLACK)
    game = Game(white, black, board)
    game.current_player = black

    assert board.is_in_check(Color.BLACK) is False
    assert board.is_stalemate(Color.BLACK) is True
    assert game.is_game_over() is True

def test_game_rejects_move_after_checkmate():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("b7", Piece(Color.WHITE, PieceType.QUEEN, "b7"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))

    white = Player(Color.WHITE)
    black = Player(Color.BLACK)
    game = Game(white, black, board)
    game.current_player = black

    assert board.is_checkmate(Color.BLACK) is True

    board_before = [column[:] for column in board.matrix]
    history_before = game.move_history.copy()

    result = game.make_move("a8", "a7")

    assert result is False
    assert board.matrix == board_before
    assert game.move_history == history_before
    assert game.current_player == black

def test_game_rejects_move_after_stalemate():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("c7", Piece(Color.WHITE, PieceType.QUEEN, "c7"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))

    white = Player(Color.WHITE)
    black = Player(Color.BLACK)
    game = Game(white, black, board)
    game.current_player = black

    assert board.is_in_check(Color.BLACK) is False
    assert board.is_stalemate(Color.BLACK) is True
    assert game.is_game_over() is True

    board_before = [column[:] for column in board.matrix]
    history_before = game.move_history.copy()

    result = game.make_move("a8", "a7")

    assert result is False
    assert board.matrix == board_before
    assert game.move_history == history_before
    assert game.current_player == black



def test_game_detects_checkmate_after_successful_move():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))
    board.set_cell("b6", Piece(Color.WHITE, PieceType.QUEEN, "b6"))

    white = Player(Color.WHITE)
    black = Player(Color.BLACK)
    game = Game(white, black, board)

    assert game.current_player == white
    assert game.is_game_over() is False

    result = game.make_move("b6", "b7")

    assert result is True
    assert board.is_checkmate(Color.BLACK) is True
    assert game.current_player == black
    assert game.is_game_over() is True

def test_game_detects_stalemate_after_successful_move():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))
    board.set_cell("d7", Piece(Color.WHITE, PieceType.QUEEN, "d7"))

    white = Player(Color.WHITE)
    black = Player(Color.BLACK)
    game = Game(white, black, board)

    assert game.is_game_over() is False

    result = game.make_move("d7", "c7")

    assert result is True
    assert board.is_in_check(Color.BLACK) is False
    assert board.is_stalemate(Color.BLACK) is True
    assert game.current_player == black
    assert game.is_game_over() is True


def test_undo_is_forbidden_after_checkmate():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))
    board.set_cell("b6", Piece(Color.WHITE, PieceType.QUEEN, "b6"))

    white = Player(Color.WHITE)
    black = Player(Color.BLACK)
    game = Game(white, black, board)

    assert game.make_move("b6", "b7") is True
    assert board.is_checkmate(Color.BLACK) is True
    assert game.is_game_over() is True

    history_before = game.move_history.copy()
    queen = board.get_cell("b7")

    assert game.undo_move() is False
    assert game.is_game_over() is True
    assert board.get_cell("b7") is queen
    assert board.get_cell("b6") is None
    assert game.move_history == history_before
    assert game.current_player is black


def test_undo_is_forbidden_after_stalemate():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("a8", Piece(Color.BLACK, PieceType.KING, "a8"))
    board.set_cell("c6", Piece(Color.WHITE, PieceType.KING, "c6"))
    board.set_cell("d7", Piece(Color.WHITE, PieceType.QUEEN, "d7"))

    white = Player(Color.WHITE)
    black = Player(Color.BLACK)
    game = Game(white, black, board)

    assert game.make_move("d7", "c7") is True
    assert board.is_stalemate(Color.BLACK) is True
    assert game.is_game_over() is True

    history_before = game.move_history.copy()
    queen = board.get_cell("c7")

    assert game.undo_move() is False
    assert game.is_game_over() is True
    assert board.is_stalemate(Color.BLACK) is True
    assert board.get_cell("c7") is queen
    assert board.get_cell("d7") is None
    assert game.move_history == history_before
    assert game.current_player is black

def test_white_kingside_castling(game):
    board = game.board
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("h1", Piece(Color.WHITE, PieceType.ROOK, "h1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    game.current_player = (
        game.player_1
        if game.player_1.color == Color.WHITE
        else game.player_2
    )

    result = game.make_move("e1", "g1")

    assert result is True
    assert board.get_cell("g1").piece_type == PieceType.KING
    assert board.get_cell("f1").piece_type == PieceType.ROOK
    assert board.get_cell("e1") is None
    assert board.get_cell("h1") is None

@pytest.fixture
def board():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]
    return board


def put_piece(board, color, piece_type, position):
    piece = Piece(color, piece_type, position)
    board.set_cell(position, piece)
    return piece


@pytest.mark.parametrize(
    "king_pos, rook_pos, target_pos, color",
    [
        ("e1", "h1", "g1", Color.WHITE),
        ("e1", "a1", "c1", Color.WHITE),
        ("e8", "h8", "g8", Color.BLACK),
        ("e8", "a8", "c8", Color.BLACK),
    ],
)
def test_castling_allowed(board, king_pos, rook_pos, target_pos, color):
    put_piece(board, color, PieceType.KING, king_pos)
    put_piece(board, color, PieceType.ROOK, rook_pos)

    assert board.castling(king_pos, target_pos, []) is True


def test_castling_king_already_moved(board):
    king = put_piece(board, Color.WHITE, PieceType.KING, "e1")
    put_piece(board, Color.WHITE, PieceType.ROOK, "h1")

    move = type("Move", (), {"piece": king})()

    assert board.castling("e1", "g1", [move]) is False


def test_castling_rook_already_moved(board):
    put_piece(board, Color.WHITE, PieceType.KING, "e1")
    rook = put_piece(board, Color.WHITE, PieceType.ROOK, "h1")

    move = type("Move", (), {"piece": rook})()

    assert board.castling("e1", "g1", [move]) is False


def test_castling_blocked(board):
    put_piece(board, Color.WHITE, PieceType.KING, "e1")
    put_piece(board, Color.WHITE, PieceType.ROOK, "h1")
    put_piece(board, Color.WHITE, PieceType.KNIGHT, "f1")

    assert board.castling("e1", "g1", []) is False


def test_castling_king_in_check(board):
    put_piece(board, Color.WHITE, PieceType.KING, "e1")
    put_piece(board, Color.WHITE, PieceType.ROOK, "h1")
    put_piece(board, Color.BLACK, PieceType.ROOK, "e8")

    assert board.castling("e1", "g1", []) is False

def test_castling_through_attacked_cell(board):
    put_piece(board, Color.WHITE, PieceType.KING, "e1")
    put_piece(board, Color.WHITE, PieceType.ROOK, "h1")
    put_piece(board, Color.BLACK, PieceType.ROOK, "f8")

    assert board.castling("e1", "g1", []) is False


def test_long_castling_blocked_on_b1(board):
    put_piece(board, Color.WHITE, PieceType.KING, "e1")
    put_piece(board, Color.WHITE, PieceType.ROOK, "a1")
    put_piece(board, Color.WHITE, PieceType.KNIGHT, "b1")

    assert board.castling("e1", "c1", []) is False


@pytest.mark.parametrize(
    "king_start, king_target, rook_start, rook_target, color",
    [
        ("e1", "g1", "h1", "f1", Color.WHITE),
        ("e1", "c1", "a1", "d1", Color.WHITE),
        ("e8", "g8", "h8", "f8", Color.BLACK),
        ("e8", "c8", "a8", "d8", Color.BLACK),
    ],
)
def test_execute_castling(board, king_start, king_target, rook_start, rook_target, color):
    king = put_piece(board, color, PieceType.KING, king_start)
    rook = put_piece(board, color, PieceType.ROOK, rook_start)

    result = board.execute_castling(
        king_start, king_target, rook_start, rook_target
    )

    assert result is True
    assert board.get_cell(king_start) is None
    assert board.get_cell(rook_start) is None
    assert board.get_cell(king_target) is king
    assert board.get_cell(rook_target) is rook
    assert king.position == king_target
    assert rook.position == rook_target

def test_execute_castling_without_king(board):
    put_piece(board, Color.WHITE, PieceType.ROOK, "h1")

    assert board.execute_castling("e1", "g1", "h1", "f1") is False

def test_execute_castling_without_rook(board):
    put_piece(board, Color.WHITE, PieceType.KING, "e1")

    assert board.execute_castling("e1", "g1", "h1", "f1") is False

def test_execute_castling_occupied_king_target(board):
    put_piece(board, Color.WHITE, PieceType.KING, "e1")
    put_piece(board, Color.WHITE, PieceType.ROOK, "h1")
    put_piece(board, Color.BLACK, PieceType.KNIGHT, "g1")

    assert board.execute_castling("e1", "g1", "h1", "f1") is False

def test_execute_castling_occupied_rook_target(board):
    put_piece(board, Color.WHITE, PieceType.KING, "e1")
    put_piece(board, Color.WHITE, PieceType.ROOK, "h1")
    put_piece(board, Color.BLACK, PieceType.KNIGHT, "f1")

    assert board.execute_castling("e1", "g1", "h1", "f1") is False

@pytest.fixture
def game(board):
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    return Game(player_1, player_2, board)


@pytest.mark.parametrize(
    "king_start, king_target, rook_start, rook_target, color",
    [
        ("e1", "g1", "h1", "f1", Color.WHITE),
        ("e1", "c1", "a1", "d1", Color.WHITE),
        ("e8", "g8", "h8", "f8", Color.BLACK),
        ("e8", "c8", "a8", "d8", Color.BLACK),
    ],
)
def test_game_castling(
    game, king_start, king_target, rook_start, rook_target, color
):
    if color == Color.BLACK:
        game.current_player = game.player_2

    king = put_piece(game.board, color, PieceType.KING, king_start)
    rook = put_piece(game.board, color, PieceType.ROOK, rook_start)

    result = game.make_move(king_start, king_target)

    assert result is True
    assert game.board.get_cell(king_target) is king
    assert game.board.get_cell(rook_target) is rook
    assert game.board.get_cell(king_start) is None
    assert game.board.get_cell(rook_start) is None

    assert len(game.move_history) == 1
    assert game.move_history[0].piece is king
    assert game.move_history[0].move_from == king_start
    assert game.move_history[0].move_to == king_target

    assert game.current_player == (
        game.player_2 if color == Color.WHITE else game.player_1
    )

def test_game_normal_move(game):
    pawn = put_piece(game.board, Color.WHITE, PieceType.PAWN, "e2")

    result = game.make_move("e2", "e4")

    assert result is True
    assert game.board.get_cell("e2") is None
    assert game.board.get_cell("e4") is pawn
    assert len(game.move_history) == 1
    assert game.move_history[0].piece is pawn
    assert game.current_player == game.player_2


def test_game_castling_while_in_check(game):
    king = put_piece(game.board, Color.WHITE, PieceType.KING, "e1")
    rook = put_piece(game.board, Color.WHITE, PieceType.ROOK, "h1")
    put_piece(game.board, Color.BLACK, PieceType.ROOK, "e8")

    result = game.make_move("e1", "g1")

    assert result is False
    assert game.board.get_cell("e1") is king
    assert game.board.get_cell("h1") is rook
    assert game.board.get_cell("g1") is None
    assert game.move_history == []
    assert game.current_player == game.player_1

@pytest.mark.parametrize(
    "position, color, new_type",
    [
        ("e8", Color.WHITE, PieceType.QUEEN),
        ("e1", Color.BLACK, PieceType.ROOK),
        ("a8", Color.WHITE, PieceType.KNIGHT),
        ("h1", Color.BLACK, PieceType.BISHOP),
    ],
)
def test_pawn_change(board, position, color, new_type):
    pawn = put_piece(board, color, PieceType.PAWN, position)

    result = board.pawn_change(position, new_type)

    new_piece = board.get_cell(position)

    assert result is True
    assert new_piece is not pawn
    assert new_piece.piece_type == new_type
    assert new_piece.color == color
    assert new_piece.position == position


@pytest.mark.parametrize(
    "position, color, piece_type, new_type",
    [
        ("e7", Color.WHITE, PieceType.PAWN, PieceType.QUEEN),
        ("e8", Color.WHITE, PieceType.ROOK, PieceType.QUEEN),
        ("e8", Color.WHITE, None, PieceType.QUEEN),
        ("e8", Color.WHITE, PieceType.PAWN, PieceType.KING),
    ],
)
def test_pawn_change_invalid(board, position, color, piece_type, new_type):
    if piece_type is not None:
        put_piece(board, color, piece_type, position)

    result = board.pawn_change(position, new_type)

    assert result is False

@pytest.mark.parametrize(
    "start, target, color, new_type",
    [
        ("e7", "e8", Color.WHITE, PieceType.QUEEN),
        ("a7", "a8", Color.WHITE, PieceType.KNIGHT),
        ("e2", "e1", Color.BLACK, PieceType.ROOK),
        ("h2", "h1", Color.BLACK, PieceType.BISHOP),
    ],
)
def test_game_pawn_promotion(game, board, start, target, color, new_type):
    pawn = put_piece(board, color, PieceType.PAWN, start)

    game.current_player = (
        game.player_1 if color == Color.WHITE
        else game.player_2
    )

    result = game.make_move(start, target, new_type)

    promoted_piece = board.get_cell(target)

    assert result is True
    assert board.get_cell(start) is None
    assert promoted_piece is not pawn
    assert promoted_piece.piece_type == new_type
    assert promoted_piece.color == color
    assert promoted_piece.position == target
    assert len(game.move_history) == 1
    assert game.current_player.color != color


@pytest.mark.parametrize(
    "new_type",
    [None, PieceType.KING, PieceType.PAWN],
)
def test_game_invalid_promotion(game, board, new_type):
    pawn = put_piece(board, Color.WHITE, PieceType.PAWN, "e7")

    result = game.make_move("e7", "e8", new_type)

    assert result is False
    assert board.get_cell("e7") is pawn
    assert board.get_cell("e8") is None
    assert len(game.move_history) == 0
    assert game.current_player == game.player_1


def test_game_normal_pawn_move(game, board):
    pawn = put_piece(board, Color.WHITE, PieceType.PAWN, "e2")

    result = game.make_move("e2", "e3")

    assert result is True
    assert board.get_cell("e2") is None
    assert board.get_cell("e3") is pawn
    assert pawn.position == "e3"
    assert len(game.move_history) == 1
    assert game.current_player == game.player_2


import pytest


@pytest.fixture
def en_passant_game():
    board = Board()
    game = Game(Player(Color.WHITE), Player(Color.BLACK), board)
    return game, board


def test_white_en_passant(en_passant_game):
    game, board = en_passant_game

    assert game.make_move("e2", "e4") is True
    assert game.make_move("a7", "a6") is True
    assert game.make_move("e4", "e5") is True
    assert game.make_move("d7", "d5") is True

    pawn = board.get_cell("e5")
    enemy_pawn = board.get_cell("d5")

    result = game.make_move("e5", "d6")

    assert result is True
    assert board.get_cell("d6") is pawn
    assert board.get_cell("d5") is None
    assert board.get_cell("e5") is None
    assert game.move_history[-1].capture_piece is enemy_pawn
    assert game.move_history[-1].is_en_passant is True


def test_black_en_passant(en_passant_game):
    game, board = en_passant_game

    assert game.make_move("a2", "a3") is True
    assert game.make_move("d7", "d5") is True
    assert game.make_move("a3", "a4") is True
    assert game.make_move("d5", "d4") is True
    assert game.make_move("e2", "e4") is True

    pawn = board.get_cell("d4")

    result = game.make_move("d4", "e3")

    assert result is True
    assert board.get_cell("e3") is pawn
    assert board.get_cell("e4") is None
    assert board.get_cell("d4") is None
    assert game.move_history[-1].is_en_passant is True


def test_en_passant_undo(en_passant_game):
    game, board = en_passant_game

    assert game.make_move("e2", "e4") is True
    assert game.make_move("a7", "a6") is True
    assert game.make_move("e4", "e5") is True
    assert game.make_move("d7", "d5") is True

    white_pawn = board.get_cell("e5")
    black_pawn = board.get_cell("d5")

    assert game.make_move("e5", "d6") is True

    result = game.undo_move()

    assert result is True
    assert board.get_cell("e5") is white_pawn
    assert board.get_cell("d5") is black_pawn
    assert board.get_cell("d6") is None
    assert white_pawn.position == "e5"
    assert black_pawn.position == "d5"
    assert game.current_player.color == Color.WHITE


def test_en_passant_only_immediately(en_passant_game):
    game, board = en_passant_game

    assert game.make_move("e2", "e4") is True
    assert game.make_move("a7", "a6") is True
    assert game.make_move("e4", "e5") is True
    assert game.make_move("d7", "d5") is True

    # Белые пропускают возможность взятия
    assert game.make_move("a2", "a3") is True
    assert game.make_move("a6", "a5") is True

    result = game.make_move("e5", "d6")

    assert result is False
    assert board.get_cell("e5") is not None
    assert board.get_cell("d5") is not None
    assert board.get_cell("d6") is None



def test_en_passant_exposes_king(game, board):
    king = put_piece(board, Color.WHITE, PieceType.KING, "a5")
    pawn = put_piece(board, Color.WHITE, PieceType.PAWN, "e5")
    enemy_pawn = put_piece(board, Color.BLACK, PieceType.PAWN, "d7")
    rook = put_piece(board, Color.BLACK, PieceType.ROOK, "h5")

    # Для полноты позиции добавляем чёрного короля
    put_piece(board, Color.BLACK, PieceType.KING, "a8")

    # Чёрная пешка делает двойной ход
    game.current_player = (
        game.player_1
        if game.player_1.color == Color.BLACK
        else game.player_2
    )
    assert game.make_move("d7", "d5") is True

    # Белые пытаются выполнить en passant
    result = game.make_move("e5", "d6")

    # Ход должен быть запрещён
    assert result is False

    # Фигуры остаются на своих местах
    assert board.get_cell("e5") is pawn
    assert board.get_cell("d5") is enemy_pawn
    assert board.get_cell("d6") is None
    assert board.get_cell("h5") is rook
    assert board.get_cell("a5") is king

def test_insufficient_material_kings_only():
    board = Board()

    for x_index in range(8):
        for y_index in range(8):
            piece = board.matrix[x_index][y_index]

            if piece is not None and piece.piece_type is not PieceType.KING:
                coordinate = board.gen_coordinate(x_index, y_index)
                board.set_cell(coordinate, None)

    assert board.is_insufficient_material() is True

def test_insufficient_material_one_knight():
    board = Board()

    for x in range(8):
        for y in range(8):
            piece = board.matrix[x][y]
            if piece is not None and piece.piece_type not in (
                PieceType.KING, PieceType.KNIGHT
            ):
                board.set_cell(board.gen_coordinate(x, y), None)

    # Оставляем только одного коня
    board.set_cell("b8", None)
    board.set_cell("g1", None)
    board.set_cell("g8", None)

    assert board.is_insufficient_material() is True


def test_insufficient_material_one_bishop():
    board = Board()

    for x in range(8):
        for y in range(8):
            piece = board.matrix[x][y]
            if piece is not None and piece.piece_type not in (
                PieceType.KING, PieceType.BISHOP
            ):
                board.set_cell(board.gen_coordinate(x, y), None)

    # Удаляем трёх из четырёх слонов
    for coordinate in ("c8", "f8", "f1"):
        board.set_cell(coordinate, None)

    assert board.is_insufficient_material() is True


def test_insufficient_material_bishops_same_square_color():
    board = Board()

    for x in range(8):
        for y in range(8):
            board.matrix[x][y] = None

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))
    board.set_cell("c1", Piece(Color.WHITE, PieceType.BISHOP, "c1"))
    board.set_cell("f8", Piece(Color.BLACK, PieceType.BISHOP, "f8"))

    assert board.is_insufficient_material() is True


def test_insufficient_material_bishops_different_square_colors():
    board = Board()

    for x in range(8):
        for y in range(8):
            board.matrix[x][y] = None

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))
    board.set_cell("c1", Piece(Color.WHITE, PieceType.BISHOP, "c1"))
    board.set_cell("c8", Piece(Color.BLACK, PieceType.BISHOP, "c8"))

    assert board.is_insufficient_material() is False


def test_game_over_insufficient_material():
    board = Board()

    for x in range(8):
        for y in range(8):
            piece = board.matrix[x][y]

            if piece is not None and piece.piece_type is not PieceType.KING:
                board.set_cell(board.gen_coordinate(x, y), None)

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)

    game = Game(player_1, player_2, board)

    assert board.is_insufficient_material() is True
    assert game.is_game_over() is True


import pytest

@pytest.mark.parametrize(
    "king_start, king_target, rook_start, rook_target",
    [
        ("e1", "g1", "h1", "f1"),
        ("e1", "c1", "a1", "d1"),
        ("e8", "g8", "h8", "f8"),
        ("e8", "c8", "a8", "d8"),
    ]
)
def test_undo_castling(
    king_start, king_target, rook_start, rook_target
):
    board = Board()

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)

    game = Game(player_1, player_2, board)

    # Убираем фигуры, мешающие рокировке
    for cell in ("b1", "c1", "d1", "f1", "g1",
                 "b8", "c8", "d8", "f8", "g8"):
        game.board.set_cell(cell, None)

    king = game.board.get_cell(king_start)
    rook = game.board.get_cell(rook_start)

    # Выбираем игрока нужного цвета
    game.current_player = (
        game.player_1
        if game.player_1.color == king.color
        else game.player_2
    )

    original_player = game.current_player
    history_length = len(game.move_history)

    # Выполняем рокировку
    assert game.make_move(king_start, king_target) is True

    assert game.board.get_cell(king_target) is king
    assert game.board.get_cell(rook_target) is rook
    assert game.move_history[-1].is_castling is True

    # Отменяем рокировку
    assert game.undo_move() is True

    # Проверяем возвращение фигур
    assert game.board.get_cell(king_start) is king
    assert game.board.get_cell(rook_start) is rook

    # Проверяем освобождение клеток
    assert game.board.get_cell(king_target) is None
    assert game.board.get_cell(rook_target) is None

    # Проверяем внутренние координаты
    assert king.position == king_start
    assert rook.position == rook_start

    # Проверяем историю и очередь игрока
    assert len(game.move_history) == history_length
    assert game.current_player is original_player

@pytest.mark.parametrize(
    "start, target, color, promotion_type",
    [
        ("e7", "e8", Color.WHITE, PieceType.QUEEN),
        ("a7", "a8", Color.WHITE, PieceType.KNIGHT),
        ("e2", "e1", Color.BLACK, PieceType.ROOK),
        ("h2", "h1", Color.BLACK, PieceType.BISHOP),
    ]
)
def test_undo_promotion(start, target, color, promotion_type):
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    # Подготавливаем пустую доску
    for file in "abcdefgh":
        for rank in "12345678":
            board.set_cell(f"{file}{rank}", None)

    # Расставляем королей
    board.set_cell("b1", Piece(Color.WHITE, PieceType.KING, "b1"))
    board.set_cell("g8", Piece(Color.BLACK, PieceType.KING, "g8"))

    board.set_cell("d2", Piece(Color.WHITE, PieceType.PAWN, "d2"))

    # Создаём пешку
    pawn = Piece(color, PieceType.PAWN, start)
    board.set_cell(start, pawn)

    game.current_player = player_1 if color == Color.WHITE else player_2
    original_player = game.current_player

    # Превращаем пешку
    assert game.make_move(start, target, promotion_type) is True

    promoted_piece = board.get_cell(target)
    assert promoted_piece.piece_type == promotion_type
    assert game.move_history[-1].is_promotion is True

    # Отменяем превращение
    assert game.undo_move() is True

    assert board.get_cell(start) is pawn
    assert pawn.piece_type == PieceType.PAWN
    assert pawn.position == start
    assert board.get_cell(target) is None
    assert game.current_player is original_player
    assert len(game.move_history) == 0

@pytest.mark.parametrize(
    "start, target, color, promotion_type",
    [
        ("e7", "f8", Color.WHITE, PieceType.QUEEN),
        ("d7", "c8", Color.WHITE, PieceType.KNIGHT),
        ("e2", "f1", Color.BLACK, PieceType.ROOK),
        ("d2", "c1", Color.BLACK, PieceType.BISHOP),
    ]
)
def test_undo_promotion_with_capture(
    start, target, color, promotion_type
):
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    # Очищаем доску
    for file in "abcdefgh":
        for rank in "12345678":
            board.set_cell(f"{file}{rank}", None)

    # Расставляем королей вне маршрута пешек
    board.set_cell(
        "b1", Piece(Color.WHITE, PieceType.KING, "b1")
    )
    board.set_cell(
        "g8", Piece(Color.BLACK, PieceType.KING, "g8")
    )

    # Создаём пешку и фигуру противника
    enemy_color = (
        Color.BLACK if color == Color.WHITE else Color.WHITE
    )

    pawn = Piece(color, PieceType.PAWN, start)
    captured = Piece(enemy_color, PieceType.ROOK, target)

    board.set_cell(start, pawn)
    board.set_cell(target, captured)

    game.current_player = (
        player_1 if color == Color.WHITE else player_2
    )
    original_player = game.current_player

    # Превращение со взятием
    assert game.make_move(start, target, promotion_type) is True

    promoted = board.get_cell(target)

    assert promoted.piece_type == promotion_type
    assert board.get_cell(start) is None
    assert game.move_history[-1].capture_piece is captured
    assert game.move_history[-1].is_promotion is True

    # Отмена хода
    assert game.undo_move() is True

    # Пешка вернулась на исходную клетку
    assert board.get_cell(start) is pawn
    assert pawn.piece_type == PieceType.PAWN
    assert pawn.position == start

    # Захваченная фигура восстановлена
    assert board.get_cell(target) is captured
    assert captured.position == target

    # История и очередь игрока восстановлены
    assert game.current_player is original_player
    assert len(game.move_history) == 0

import pytest

@pytest.mark.parametrize(
    "piece_type, start, target",
    [
        (PieceType.KING, "e1", "e2"),
        (PieceType.ROOK, "h1", "h2"),
        (PieceType.KING, "e8", "e7"),
        (PieceType.ROOK, "h8", "h7"),
    ]
)
def test_castling_rights_restored_after_undo(
    piece_type, start, target
):
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    color = Color.WHITE if start[1] == "1" else Color.BLACK
    rank = "1" if color == Color.WHITE else "8"

    king = Piece(color, PieceType.KING, f"e{rank}")
    rook = Piece(color, PieceType.ROOK, f"h{rank}")

    board.set_cell(f"e{rank}", king)
    board.set_cell(f"h{rank}", rook)

    enemy_king_position = "a8" if color == Color.WHITE else "a1"
    enemy_color = Color.BLACK if color == Color.WHITE else Color.WHITE

    board.set_cell(
        enemy_king_position,
        Piece(enemy_color, PieceType.KING, enemy_king_position)
    )

    game.current_player = (
        player_1 if color == Color.WHITE else player_2
    )

    king_start = f"e{rank}"
    king_target = f"g{rank}"

    # Изначально рокировка разрешена
    assert board.castling(
        king_start, king_target, game.move_history
    ) is True

    # Делаем ход королём или ладьёй
    assert game.make_move(start, target) is True

    # После хода право на рокировку потеряно
    assert board.castling(
        king_start, king_target, game.move_history
    ) is False

    # Отменяем ход
    assert game.undo_move() is True

    # Право на рокировку восстановлено
    assert board.castling(
        king_start, king_target, game.move_history
    ) is True

    assert len(game.move_history) == 0


def test_game_undo_multiple_moves_restores_initial_state():
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    # Сохраняем начальное состояние доски
    initial_board = [row[:] for row in board.matrix]

    initial_positions = {
        id(piece): piece.position
        for row in board.matrix
        for piece in row
        if piece is not None
    }

    # Сохраняем исходные объекты пешек
    white_pawn = board.get_cell("e2")
    black_pawn = board.get_cell("d7")

    # Три последовательных хода
    assert game.make_move("e2", "e4") is True
    assert game.make_move("d7", "d5") is True
    assert game.make_move("e4", "d5") is True

    # Проверяем состояние после взятия
    assert board.get_cell("d5") is white_pawn
    assert board.get_cell("d7") is None
    assert board.get_cell("e2") is None
    assert len(game.move_history) == 3
    assert game.current_player is player_2

    # Отменяем все три хода
    assert game.undo_move() is True
    assert game.undo_move() is True
    assert game.undo_move() is True

    # Проверяем каждую клетку доски
    for x in range(8):
        for y in range(8):
            assert board.matrix[x][y] is initial_board[x][y]

    # Проверяем координаты всех фигур
    for row in board.matrix:
        for piece in row:
            if piece is not None:
                assert piece.position == initial_positions[id(piece)]

    # Проверяем восстановление пешек
    assert board.get_cell("e2") is white_pawn
    assert board.get_cell("d7") is black_pawn

    # Проверяем состояние партии
    assert game.current_player is player_1
    assert game.move_history == []


import pytest


@pytest.mark.parametrize(
    "color, king_start, king_target, rook_start, rook_target",
    [
        (Color.WHITE, "e1", "g1", "h1", "f1"),
        (Color.WHITE, "e1", "c1", "a1", "d1"),
        (Color.BLACK, "e8", "g8", "h8", "f8"),
        (Color.BLACK, "e8", "c8", "a8", "d8"),
    ]
)
def test_castling_with_following_move_and_undo(
    color, king_start, king_target, rook_start, rook_target
):
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    enemy_color = (
        Color.BLACK if color == Color.WHITE else Color.WHITE
    )

    king = Piece(color, PieceType.KING, king_start)
    rook = Piece(color, PieceType.ROOK, rook_start)

    # Король противника находится далеко от рокировки
    enemy_king_position = "a8" if color == Color.WHITE else "a1"
    enemy_rook_position = "h8" if color == Color.WHITE else "h1"
    enemy_rook_target = "h7" if color == Color.WHITE else "h2"

    enemy_king = Piece(
        enemy_color, PieceType.KING, enemy_king_position
    )
    enemy_rook = Piece(
        enemy_color, PieceType.ROOK, enemy_rook_position
    )

    for position, piece in [
        (king_start, king),
        (rook_start, rook),
        (enemy_king_position, enemy_king),
        (enemy_rook_position, enemy_rook),
    ]:
        board.set_cell(position, piece)

    game.current_player = (
        player_1 if color == Color.WHITE else player_2
    )

    original_player = game.current_player

    # Проверяем, что рокировка изначально разрешена
    assert board.castling(
        king_start, king_target, game.move_history
    ) is True

    # 1. Выполняем рокировку
    assert game.make_move(king_start, king_target) is True

    assert board.get_cell(king_target) is king
    assert board.get_cell(rook_target) is rook
    assert king.position == king_target
    assert rook.position == rook_target
    assert len(game.move_history) == 1

    # 2. Противник делает обычный ход
    assert game.make_move(
        enemy_rook_position, enemy_rook_target
    ) is True

    assert len(game.move_history) == 2
    assert game.current_player is original_player

    # 3. Отменяем ход противника
    assert game.undo_move() is True

    assert board.get_cell(enemy_rook_position) is enemy_rook
    assert board.get_cell(enemy_rook_target) is None
    assert enemy_rook.position == enemy_rook_position
    assert len(game.move_history) == 1

    # 4. Отменяем рокировку
    assert game.undo_move() is True

    # 5. Проверяем восстановление фигур
    assert board.get_cell(king_start) is king
    assert board.get_cell(rook_start) is rook

    assert board.get_cell(king_target) is None
    assert board.get_cell(rook_target) is None

    assert king.position == king_start
    assert rook.position == rook_start

    # Проверяем состояние партии
    assert game.current_player is original_player
    assert game.move_history == []

    # После отмены рокировка снова разрешена
    assert board.castling(
        king_start, king_target, game.move_history
    ) is True


def test_en_passant_sequence_and_full_undo():
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    # Сохраняем исходное состояние
    initial_board = [row[:] for row in board.matrix]

    initial_positions = {
        id(piece): piece.position
        for row in board.matrix
        for piece in row
        if piece is not None
    }

    white_pawn = board.get_cell("e2")
    black_pawn = board.get_cell("d7")

    # Подготавливаем взятие на проходе
    moves = [
        ("e2", "e4"),
        ("a7", "a6"),
        ("e4", "e5"),
        ("d7", "d5"),
    ]

    for start, target in moves:
        assert game.make_move(start, target) is True

    # Проверяем возможность en passant
    assert board.en_passant(
        "e5", "d6", Color.WHITE, game.move_history
    ) is True

    # Выполняем взятие на проходе
    assert game.make_move("e5", "d6") is True

    assert board.get_cell("d6") is white_pawn
    assert board.get_cell("d5") is None
    assert white_pawn.position == "d6"

    assert len(game.move_history) == 5
    assert game.move_history[-1].is_en_passant is True
    assert game.move_history[-1].capture_piece is black_pawn

    # Отменяем взятие на проходе
    assert game.undo_move() is True

    assert board.get_cell("e5") is white_pawn
    assert board.get_cell("d5") is black_pawn
    assert board.get_cell("d6") is None

    assert white_pawn.position == "e5"
    assert black_pawn.position == "d5"
    assert len(game.move_history) == 4

    # Отменяем остальные четыре хода
    for _ in range(4):
        assert game.undo_move() is True

    # Проверяем восстановление всех клеток
    for x in range(8):
        for y in range(8):
            assert board.matrix[x][y] is initial_board[x][y]

    # Проверяем координаты всех фигур
    for row in board.matrix:
        for piece in row:
            if piece is not None:
                assert piece.position == initial_positions[id(piece)]

    # Проверяем состояние партии
    assert game.current_player is player_1
    assert game.move_history == []

    # После отмены больше нечего отменять
    assert game.undo_move() is False


import pytest


@pytest.mark.parametrize(
    "color, start, target, capture",
    [
        (Color.WHITE, "a7", "a8", False),
        (Color.WHITE, "a7", "b8", True),
        (Color.BLACK, "a2", "a1", False),
        (Color.BLACK, "a2", "b1", True),
    ]
)
def test_promotion_sequence_and_full_undo(
    color, start, target, capture
):
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    enemy_color = (
        Color.BLACK if color == Color.WHITE else Color.WHITE
    )

    # Подготавливаем фигуры
    pawn = Piece(color, PieceType.PAWN, start)

    king_position = "h1" if color == Color.WHITE else "h8"
    enemy_king_position = "h8" if color == Color.WHITE else "h1"

    king = Piece(color, PieceType.KING, king_position)
    enemy_king = Piece(
        enemy_color, PieceType.KING, enemy_king_position
    )

    board.set_cell(start, pawn)
    board.set_cell(king_position, king)
    board.set_cell(enemy_king_position, enemy_king)

    captured_piece = None

    if capture:
        captured_piece = Piece(
            enemy_color, PieceType.ROOK, target
        )
        board.set_cell(target, captured_piece)

    game.current_player = (
        player_1 if color == Color.WHITE else player_2
    )
    original_player = game.current_player

    # Сохраняем исходную позицию
    initial_board = [row[:] for row in board.matrix]

    # 1. Превращаем пешку в ферзя
    assert game.make_move(
        start, target, PieceType.QUEEN
    ) is True

    promoted_piece = board.get_cell(target)

    assert promoted_piece is not pawn
    assert promoted_piece.piece_type is PieceType.QUEEN
    assert promoted_piece.color is color
    assert promoted_piece.position == target

    assert board.get_cell(start) is None
    assert len(game.move_history) == 1

    last_move = game.move_history[-1]

    assert last_move.is_promotion is True
    assert last_move.piece is pawn
    assert last_move.capture_piece is captured_piece

    # 2. Противник делает обычный ход королём
    enemy_target = (
        "h7" if color == Color.WHITE else "h2"
    )

    assert game.make_move(
        enemy_king_position, enemy_target
    ) is True

    assert board.get_cell(enemy_target) is enemy_king
    assert len(game.move_history) == 2

    # 3. Отменяем ход противника
    assert game.undo_move() is True

    assert board.get_cell(enemy_king_position) is enemy_king
    assert board.get_cell(enemy_target) is None
    assert enemy_king.position == enemy_king_position
    assert len(game.move_history) == 1

    # 4. Отменяем превращение
    assert game.undo_move() is True

    assert board.get_cell(start) is pawn
    assert pawn.piece_type is PieceType.PAWN
    assert pawn.position == start

    if capture:
        assert board.get_cell(target) is captured_piece
        assert captured_piece.position == target
    else:
        assert board.get_cell(target) is None

    # 5. Проверяем восстановление всей доски
    for x in range(8):
        for y in range(8):
            assert board.matrix[x][y] is initial_board[x][y]

    assert game.current_player is original_player
    assert game.move_history == []

    # Больше нечего отменять
    assert game.undo_move() is False


def test_cannot_capture_enemy_king():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(
        Color.WHITE, PieceType.KING, "a1"
    )
    black_king = Piece(
        Color.BLACK, PieceType.KING, "e8"
    )
    white_rook = Piece(
        Color.WHITE, PieceType.ROOK, "e7"
    )

    board.set_cell("a1", white_king)
    board.set_cell("e8", black_king)
    board.set_cell("e7", white_rook)

    # Белая ладья пытается захватить чёрного короля
    result = game.make_move("e7", "e8")

    # Такой ход должен быть запрещён
    assert result is False

    # Доска не должна измениться
    assert board.get_cell("e7") is white_rook
    assert board.get_cell("e8") is black_king

    assert white_rook.position == "e7"
    assert black_king.position == "e8"

    # История и очередь игрока не меняются
    assert game.move_history == []
    assert game.current_player is player_1



def test_game_rejects_move_after_checkmate_on_board():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, "f6")
    white_queen = Piece(Color.WHITE, PieceType.QUEEN, "g7")
    black_king = Piece(Color.BLACK, PieceType.KING, "h8")
    black_rook = Piece(Color.BLACK, PieceType.ROOK, "a8")

    board.set_cell("f6", white_king)
    board.set_cell("g7", white_queen)
    board.set_cell("h8", black_king)
    board.set_cell("a8", black_rook)

    game.current_player = player_2

    assert board.is_checkmate(Color.BLACK) is True
    assert game.is_game_over() is True

    # Даже ладья не может двигаться после мата
    assert game.make_move("a8", "a7") is False

    assert board.get_cell("a8") is black_rook
    assert board.get_cell("a7") is None
    assert game.move_history == []



def test_two_knights_vs_king_not_insufficient_material():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell(
        "e1", Piece(Color.WHITE, PieceType.KING, "e1")
    )
    board.set_cell(
        "e8", Piece(Color.BLACK, PieceType.KING, "e8")
    )
    board.set_cell(
        "b1", Piece(Color.WHITE, PieceType.KNIGHT, "b1")
    )
    board.set_cell(
        "g1", Piece(Color.WHITE, PieceType.KNIGHT, "g1")
    )

    assert board.is_insufficient_material() is False


def test_opposite_knights_not_insufficient_material():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    board.set_cell("b1", Piece(Color.WHITE, PieceType.KNIGHT, "b1"))
    board.set_cell("g8", Piece(Color.BLACK, PieceType.KNIGHT, "g8"))

    assert board.is_insufficient_material() is False


def test_bishop_vs_knight_not_insufficient_material():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    black_king = Piece(Color.BLACK, PieceType.KING, "e8")
    white_bishop = Piece(Color.WHITE, PieceType.BISHOP, "c1")
    black_knight = Piece(Color.BLACK, PieceType.KNIGHT, "g8")

    board.set_cell("e1", white_king)
    board.set_cell("e8", black_king)
    board.set_cell("c1", white_bishop)
    board.set_cell("g8", black_knight)

    assert board.is_insufficient_material() is False


def test_legal_move_preserves_piece_state():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    black_king = Piece(Color.BLACK, PieceType.KING, "e8")
    white_rook = Piece(Color.WHITE, PieceType.ROOK, "a1")
    black_knight = Piece(Color.BLACK, PieceType.KNIGHT, "a6")

    board.set_cell("e1", white_king)
    board.set_cell("e8", black_king)
    board.set_cell("a1", white_rook)
    board.set_cell("a6", black_knight)

    # Сохраняем состояние до проверки
    original_board = [row[:] for row in board.matrix]
    original_positions = {
        piece: piece.position
        for row in board.matrix
        for piece in row
        if piece is not None
    }

    moves = board.legal_move("a1")

    # Взятие коня должно быть допустимым
    assert "a6" in moves

    # Расположение объектов на доске не изменилось
    for row_index in range(8):
        for col_index in range(8):
            assert (
                board.matrix[row_index][col_index]
                is original_board[row_index][col_index]
            )

    # Внутренние координаты фигур тоже не изменились
    for piece, original_position in original_positions.items():
        assert piece.position == original_position



def test_legal_move_preserves_castling_rights():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    white_rook = Piece(Color.WHITE, PieceType.ROOK, "h1")
    black_king = Piece(Color.BLACK, PieceType.KING, "e8")

    board.set_cell("e1", white_king)
    board.set_cell("h1", white_rook)
    board.set_cell("e8", black_king)

    # Проверяем возможность рокировки до расчёта ходов
    castling_before = board.castling(
        "e1", "h1", "g1"
    )

    # Вычисляем допустимые ходы короля
    board.legal_move("e1")

    # Проверяем, что возможность рокировки сохранилась
    castling_after = board.castling(
        "e1", "h1", "g1"
    )

    assert castling_before == castling_after
    assert board.get_cell("e1") is white_king
    assert board.get_cell("h1") is white_rook


def test_full_undo_sequence_with_capture():
    board = Board()

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    # Сохраняем начальное состояние
    initial_board = [row[:] for row in board.matrix]
    initial_positions = {
        piece: piece.position
        for row in board.matrix
        for piece in row
        if piece is not None
    }

    # Последовательность с взятием пешки
    moves = [
        ("e2", "e4"),
        ("d7", "d5"),
        ("e4", "d5"),
        ("d8", "d5"),
    ]

    for start, target in moves:
        assert game.make_move(start, target) is True

    assert len(game.move_history) == 4

    # Отменяем все ходы
    for _ in range(4):
        assert game.undo_move() is True

    # Проверяем полное восстановление доски
    for x in range(8):
        for y in range(8):
            assert board.matrix[x][y] is initial_board[x][y]

    # Проверяем внутренние координаты фигур
    for piece, position in initial_positions.items():
        assert piece.position == position

    # История пуста, очередь снова белых
    assert game.move_history == []
    assert game.current_player is player_1

    # Лишняя отмена невозможна
    assert game.undo_move() is False


def test_castling_forbidden_after_rook_returns():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("h1", Piece(Color.WHITE, PieceType.ROOK, "h1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    assert game.make_move("h1", "h2") is True
    assert game.make_move("e8", "e7") is True
    assert game.make_move("h2", "h1") is True
    assert game.make_move("e7", "e8") is True

    # Ладья вернулась, но право на рокировку утрачено
    assert game.make_move("e1", "g1") is False

    assert board.get_cell("e1").piece_type == PieceType.KING
    assert board.get_cell("h1").piece_type == PieceType.ROOK
    assert len(game.move_history) == 4


# def test_castling_forbidden_with_replacement_rook():
#     board = Board()
#     board.matrix = [[None for _ in range(8)] for _ in range(8)]
#
#     player_1 = Player(Color.WHITE)
#     player_2 = Player(Color.BLACK)
#     game = Game(player_1, player_2, board)
#
#     white_king = Piece(Color.WHITE, PieceType.KING, "e1")
#     replacement_rook = Piece(Color.WHITE, PieceType.ROOK, "h1")
#     black_king = Piece(Color.BLACK, PieceType.KING, "e8")
#
#     board.set_cell("e1", white_king)
#     board.set_cell("h1", replacement_rook)
#     board.set_cell("e8", black_king)
#
#     # Имитируем историю, в которой другая ладья
#     # уже перемещалась, а затем была взята.
#     original_rook = Piece(Color.WHITE, PieceType.ROOK, "h1")
#
#     previous_move = Move(
#         player_1,
#         "h1",
#         "h2",
#         None,
#         original_rook
#     )
#
#     game.move_history.append(previous_move)
#
#     # Новая ладья не должна восстанавливать право на рокировку
#     assert game.make_move("e1", "g1") is False


@pytest.mark.parametrize(
    "start, target",
    [
        ("z9", "e4"),
        ("e2", "z9"),
        ("", "e4"),
        ("e2", ""),
        ("a0", "a1"),
        ("a9", "a8"),
    ]
)
def test_game_rejects_invalid_coordinates(start, target):
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    initial_board = [row[:] for row in board.matrix]

    assert game.make_move(start, target) is False

    assert board.matrix == initial_board
    assert game.move_history == []
    assert game.current_player is player_1


@pytest.mark.parametrize(
    "position",
    ["e2", "g1", "a1", "e1"]
)
def test_game_rejects_move_to_same_square(position):
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    piece = board.get_cell(position)

    assert game.make_move(position, position) is False

    assert board.get_cell(position) is piece
    assert game.move_history == []
    assert game.current_player is player_1


def test_turn_order_after_undo_and_new_move():
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    assert game.make_move("e2", "e4") is True
    assert game.make_move("e7", "e5") is True

    assert game.undo_move() is True
    assert game.current_player is player_2

    # Чёрные выбирают другой ход
    assert game.make_move("c7", "c5") is True
    assert game.current_player is player_1

    assert board.get_cell("e5") is None
    assert board.get_cell("c5") is not None

    assert len(game.move_history) == 2

    # Отменяем новый ход чёрных
    assert game.undo_move() is True
    assert game.current_player is player_2

    assert board.get_cell("c7") is not None
    assert board.get_cell("c5") is None
    assert len(game.move_history) == 1


def test_castling_rights_restored_after_undo_m():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    white_rook = Piece(Color.WHITE, PieceType.ROOK, "h1")
    black_king = Piece(Color.BLACK, PieceType.KING, "e8")

    board.set_cell("e1", white_king)
    board.set_cell("h1", white_rook)
    board.set_cell("e8", black_king)

    # Ладья совершает ход
    assert game.make_move("h1", "h2") is True

    # Отменяем ход
    assert game.undo_move() is True

    assert board.get_cell("h1") is white_rook
    assert board.get_cell("h2") is None
    assert game.move_history == []
    assert game.current_player is player_1

    # Рокировка снова разрешена
    assert game.make_move("e1", "g1") is True

    assert board.get_cell("g1") is white_king
    assert board.get_cell("f1") is white_rook


def test_castling_can_be_repeated_after_undo():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    white_king = Piece(Color.WHITE, PieceType.KING, "e1")
    white_rook = Piece(Color.WHITE, PieceType.ROOK, "h1")
    black_king = Piece(Color.BLACK, PieceType.KING, "e8")

    board.set_cell("e1", white_king)
    board.set_cell("h1", white_rook)
    board.set_cell("e8", black_king)

    assert game.make_move("e1", "g1") is True

    assert game.undo_move() is True

    assert board.get_cell("e1") is white_king
    assert board.get_cell("h1") is white_rook
    assert game.move_history == []
    assert game.current_player is player_1

    # Повторяем рокировку
    assert game.make_move("e1", "g1") is True

    assert board.get_cell("g1") is white_king
    assert board.get_cell("f1") is white_rook
    assert len(game.move_history) == 1


def test_en_passant_not_allowed_after_undo_and_different_move():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    white_pawn = Piece(Color.WHITE, PieceType.PAWN, "e5")
    black_pawn = Piece(Color.BLACK, PieceType.PAWN, "d7")

    board.set_cell("e5", white_pawn)
    board.set_cell("d7", black_pawn)

    game.current_player = player_2

    # Чёрные создают возможность взятия на проходе
    assert game.make_move("d7", "d5") is True

    # Отменяем двойной ход
    assert game.undo_move() is True

    assert board.get_cell("d7") is black_pawn
    assert board.get_cell("d5") is None

    # Чёрные выбирают другой ход
    assert game.make_move("e8", "e7") is True

    # Белые больше не могут выполнить взятие на проходе
    assert game.make_move("e5", "d6") is False

    assert board.get_cell("e5") is white_pawn
    assert board.get_cell("d6") is None
    assert len(game.move_history) == 1


def test_en_passant_after_undo_and_repeated_double_move():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    white_pawn = Piece(Color.WHITE, PieceType.PAWN, "e5")
    black_pawn = Piece(Color.BLACK, PieceType.PAWN, "d7")

    board.set_cell("e5", white_pawn)
    board.set_cell("d7", black_pawn)

    game.current_player = player_2

    assert game.make_move("d7", "d5") is True
    assert game.undo_move() is True

    assert game.current_player is player_2
    assert game.move_history == []

    # Повторяем двойной ход
    assert game.make_move("d7", "d5") is True

    # Белые выполняют взятие на проходе
    assert game.make_move("e5", "d6") is True

    assert board.get_cell("d6") is white_pawn
    assert board.get_cell("d5") is None
    assert board.get_cell("e5") is None
    assert game.current_player is player_2
    assert len(game.move_history) == 2


def test_undo_pawn_promotion():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    white_pawn = Piece(Color.WHITE, PieceType.PAWN, "a7")
    board.set_cell("a7", white_pawn)

    # Превращаем пешку в ферзя
    assert game.make_move("a7", "a8", PieceType.QUEEN) is True

    promoted_piece = board.get_cell("a8")
    assert promoted_piece.piece_type == PieceType.QUEEN

    # Отменяем превращение
    assert game.undo_move() is True

    assert board.get_cell("a7") is white_pawn
    assert board.get_cell("a8") is None
    assert white_pawn.piece_type == PieceType.PAWN
    assert game.move_history == []
    assert game.current_player is player_1


def test_undo_promotion_with_capture():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    white_pawn = Piece(Color.WHITE, PieceType.PAWN, "b7")
    black_rook = Piece(Color.BLACK, PieceType.ROOK, "a8")

    board.set_cell("b7", white_pawn)
    board.set_cell("a8", black_rook)

    # Взятие ладьи с превращением в ферзя
    assert game.make_move("b7", "a8", PieceType.QUEEN) is True

    promoted_piece = board.get_cell("a8")
    assert promoted_piece.piece_type == PieceType.QUEEN
    assert promoted_piece.color == Color.WHITE

    # Отмена хода
    assert game.undo_move() is True

    assert board.get_cell("b7") is white_pawn
    assert board.get_cell("a8") is black_rook

    assert white_pawn.piece_type == PieceType.PAWN
    assert white_pawn.position == "b7"
    assert black_rook.position == "a8"

    assert game.move_history == []
    assert game.current_player is player_1


def test_promotion_to_different_piece_after_undo():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))

    board.set_cell("d2", Piece(Color.WHITE, PieceType.PAWN, "d2"))

    white_pawn = Piece(Color.WHITE, PieceType.PAWN, "a7")
    board.set_cell("a7", white_pawn)

    # Первое превращение — в ферзя
    assert game.make_move("a7", "a8", PieceType.QUEEN) is True
    assert game.undo_move() is True

    # Второе превращение — в коня
    assert game.make_move("a7", "a8", PieceType.KNIGHT) is True

    knight = board.get_cell("a8")

    assert knight.piece_type == PieceType.KNIGHT
    assert knight.color == Color.WHITE
    assert knight.position == "a8"

    assert board.get_cell("a7") is None
    assert len(game.move_history) == 1
    assert game.current_player is player_2

    # Отменяем и второе превращение
    assert game.undo_move() is True

    assert board.get_cell("a7") is white_pawn
    assert board.get_cell("a8") is None
    assert game.move_history == []
    assert game.current_player is player_1


def test_fools_mate_full_game():
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    assert game.make_move("f2", "f3") is True
    assert game.make_move("e7", "e5") is True
    assert game.make_move("g2", "g4") is True
    assert game.make_move("d8", "h4") is True

    # Белым объявлен мат
    assert board.is_in_check(Color.WHITE) is True
    assert board.is_checkmate(Color.WHITE) is True
    assert game.is_game_over() is True

    assert len(game.move_history) == 4
    assert game.current_player is player_1


def test_cannot_move_after_checkmate():
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    # Дурацкий мат
    assert game.make_move("f2", "f3") is True
    assert game.make_move("e7", "e5") is True
    assert game.make_move("g2", "g4") is True
    assert game.make_move("d8", "h4") is True

    assert game.is_game_over() is True

    # Сохраняем состояние партии
    initial_history_length = len(game.move_history)
    initial_player = game.current_player

    # Белые пытаются продолжить партию
    assert game.make_move("a2", "a3") is False

    # Состояние партии не должно измениться
    assert board.get_cell("a2") is not None
    assert board.get_cell("a3") is None
    assert len(game.move_history) == initial_history_length
    assert game.current_player is initial_player


def test_winner_cannot_move_after_checkmate():
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    assert game.make_move("f2", "f3") is True
    assert game.make_move("e7", "e5") is True
    assert game.make_move("g2", "g4") is True
    assert game.make_move("d8", "h4") is True

    assert game.is_game_over() is True

    # Проверяем запрет хода для победившей стороны
    game.current_player = player_2

    assert game.make_move("a7", "a6") is False

    assert board.get_cell("a7") is not None
    assert board.get_cell("a6") is None
    assert len(game.move_history) == 4


def test_game_cannot_resume_after_checkmate():
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    assert game.make_move("f2", "f3") is True
    assert game.make_move("e7", "e5") is True
    assert game.make_move("g2", "g4") is True
    assert game.make_move("d8", "h4") is True

    assert game.game_over is True

    history_before = game.move_history.copy()
    points_before = game.total_points

    assert game.undo_move() is False
    assert game.game_over is True
    assert game.is_game_over() is True
    assert game.move_history == history_before
    assert game.total_points == points_before
    assert game.current_player is player_1

    assert game.make_move("a2", "a3") is False

def test_undo_is_forbidden_after_insufficient_material():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    board.set_cell("e1", Piece(Color.WHITE, PieceType.KING, "e1"))
    board.set_cell("e8", Piece(Color.BLACK, PieceType.KING, "e8"))
    board.set_cell("a7", Piece(Color.WHITE, PieceType.PAWN, "a7"))

    white = Player(Color.WHITE)
    black = Player(Color.BLACK)
    game = Game(white, black, board)

    assert game.make_move("a7", "a8", PieceType.KNIGHT) is True
    assert game.is_game_over() is True

    history_before = game.move_history.copy()
    knight = board.get_cell("a8")

    assert game.undo_move() is False
    assert game.is_game_over() is True
    assert game.move_history == history_before
    assert board.get_cell("a8") is knight
    assert board.get_cell("a7") is None
    assert game.current_player is black

def test_rejects_promotion_argument_on_normal_move():
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    pawn = board.get_cell("e2")

    # Нельзя запрашивать превращение на обычном ходе
    assert game.make_move("e2", "e4", PieceType.QUEEN) is False

    assert board.get_cell("e2") is pawn
    assert board.get_cell("e4") is None
    assert pawn.position == "e2"
    assert game.move_history == []
    assert game.current_player is player_1


def test_castling_rejects_promotion_argument():
    board = Board()
    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)
    game = Game(player_1, player_2, board)

    # Освобождаем путь для короткой рокировки
    board.set_cell("f1", None)
    board.set_cell("g1", None)

    king = board.get_cell("e1")
    rook = board.get_cell("h1")

    # При рокировке превращение невозможно
    assert game.make_move("e1", "g1", PieceType.QUEEN) is False

    # Проверяем, что доска не изменилась
    assert board.get_cell("e1") is king
    assert board.get_cell("h1") is rook
    assert board.get_cell("f1") is None
    assert board.get_cell("g1") is None

    assert game.move_history == []
    assert game.current_player is player_1

def test_en_passant_prevents_checkmate():
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]

    pieces = {
        "a4": (Color.WHITE, PieceType.KING),
        "a5": (Color.WHITE, PieceType.PAWN),
        "c4": (Color.BLACK, PieceType.KING),
        "b5": (Color.BLACK, PieceType.PAWN),
        "a6": (Color.BLACK, PieceType.KNIGHT),
        "b2": (Color.BLACK, PieceType.ROOK),
        "c2": (Color.BLACK, PieceType.KNIGHT)
    }

    for position, (color, piece_type) in pieces.items():
        board.set_cell(
            position, Piece(color, piece_type, position)
        )

    game = Game(
        Player(Color.WHITE),
        Player(Color.BLACK),
        board
    )

    game.move_history.append(
        Move(
            game.player_2,
            "b7",
            "b5",
            None,
            board.get_cell("b5")
        )
    )

    assert board.is_in_check(Color.WHITE)
    assert not board.has_legal_moves(Color.WHITE)
    assert board.has_legal_moves(
        Color.WHITE, game.move_history
    )
    assert not game.is_game_over()
    assert game.get_legal_moves("a5") == ["b6"]











