import chess
import pytest
from levels import LEVELS

from chess_engine import Color, PieceType
from position_loader import load_position, create_game_from_fen



def test_load_classic_position():
    board, source_board, current_color = load_position(
        chess.STARTING_FEN
    )

    assert current_color == Color.WHITE
    assert board.get_cell("e1").piece_type == PieceType.KING
    assert board.get_cell("e8").color == Color.BLACK
    assert board.get_cell("a2").piece_type == PieceType.PAWN
    assert board.get_cell("e4") is None
    assert source_board.fen() == chess.STARTING_FEN
    assert all(board.castling_rights.values())
    assert board.initial_move is None

def test_load_castling_rights():
    fen = "r3k2r/8/8/8/8/8/8/R3K2R w Kq - 0 1"

    game = create_game_from_fen(fen)

    assert game.board.castling_rights == {
        "white_short": True,
        "white_long": False,
        "black_short": False,
        "black_long": True
    }

    legal_moves = game.get_legal_moves("e1")

    assert "g1" in legal_moves
    assert "c1" not in legal_moves

    assert game.make_move("e1", "g1") is True
    assert game.board.get_cell("g1").piece_type == PieceType.KING
    assert game.board.get_cell("f1").piece_type == PieceType.ROOK

    assert game.undo_move() is True
    assert "g1" in game.get_legal_moves("e1")
    assert "c1" not in game.get_legal_moves("e1")

def test_load_en_passant_position():
    fen = "4k3/8/8/3pP3/8/8/8/4K3 w - d6 0 2"

    game = create_game_from_fen(fen)

    assert game.move_history == []
    assert game.board.initial_move is not None
    assert game.board.initial_move.move_from == "d7"
    assert game.board.initial_move.move_to == "d5"

    assert "d6" in game.get_legal_moves("e5")

    assert game.undo_move() is False

    assert game.make_move("e5", "d6") is True
    assert game.board.get_cell("d5") is None
    assert game.board.get_cell("d6").color == Color.WHITE
    assert game.board.get_cell("e5") is None

    assert game.undo_move() is True

    assert game.board.get_cell("d5").color == Color.BLACK
    assert game.board.get_cell("e5").color == Color.WHITE
    assert game.board.get_cell("d6") is None

    assert "d6" in game.get_legal_moves("e5")
    assert game.undo_move() is False

def test_game_from_fen_with_black_to_move():
    fen = "4k3/3p4/8/8/8/8/4P3/4K3 b - - 0 1"

    game = create_game_from_fen(fen, evaluator=object())

    assert game.current_player.color == Color.BLACK
    assert game.analysis_board.fen() == fen
    assert game.analysis_board.turn == chess.BLACK

    assert game.get_legal_moves("e2") == []
    assert set(game.get_legal_moves("d7")) == {"d6", "d5"}

    assert game.total_points == 0
    assert game.move_history == []
    assert game.game_over is False

def test_move_and_undo_from_fen():
    class FakeEvaluator:
        def score_move(self, board, player_move):
            return 100

    fen = "4k3/3p4/8/8/8/8/4P3/4K3 b - - 0 1"

    game = create_game_from_fen(fen, evaluator=FakeEvaluator())

    assert game.make_move("d7", "d5") is True

    assert game.board.get_cell("d7") is None
    assert game.board.get_cell("d5").color == Color.BLACK
    assert game.analysis_board.piece_at(chess.D5) == chess.Piece(
        chess.PAWN, chess.BLACK
    )

    assert game.current_player.color == Color.WHITE
    assert game.total_points == 100

    assert game.undo_move() is True

    assert game.analysis_board.fen() == fen
    assert game.board.get_cell("d7").color == Color.BLACK
    assert game.board.get_cell("d5") is None
    assert game.current_player.color == Color.BLACK
    assert game.total_points == 0
    assert game.move_history == []

    assert game.undo_move() is False

@pytest.mark.parametrize("fen", [
    "invalid_fen",
    "8/8/8/8/8/8/8/4K3 w - - 0 1",
    "P3k3/8/8/8/8/8/8/4K3 w - - 0 1",
    "4k3/8/8/8/8/8/8/4K3 w KQ - 0 1",
    "4k3/8/8/8/8/8/8/4K3 w - d6 0 1"
])
def test_invalid_fen(fen):
    with pytest.raises(ValueError):
        load_position(fen)

@pytest.mark.parametrize("level_id", LEVELS.keys())
def test_level_initialization(level_id):
    level = LEVELS[level_id]

    assert level["name"]
    assert level["description"]

    game = create_game_from_fen(level["fen"])

    assert game.game_over is False
    assert game.total_points == 0
    assert game.move_history == []
    assert game.current_player.color == Color.WHITE

