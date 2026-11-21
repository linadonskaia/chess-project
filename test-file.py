import importlib.util

spec = importlib.util.spec_from_file_location(
    "chess_engine", "chess-flip-main.py"
)
chess_engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chess_engine)

Board = chess_engine.Board
Piece = chess_engine.Piece
Color = chess_engine.Color
PieceType = chess_engine.PieceType
Player = chess_engine.Player
Game = chess_engine.Game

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
    board.set_cell("b8", Piece(Color.BLACK, PieceType.ROOK, "a7"))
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


def test_undo_move_that_caused_checkmate():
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

    assert game.undo_move() is True

    assert board.get_cell("b6") is not None
    assert board.get_cell("b7") is None
    assert game.current_player == white
    assert game.move_history == []
    assert game.is_game_over() is False


def test_undo_move_that_caused_stalemate():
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

    assert game.undo_move() is True

    assert board.get_cell("d7") is not None
    assert board.get_cell("c7") is None
    assert game.current_player == white
    assert game.move_history == []
    assert game.is_game_over() is False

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







