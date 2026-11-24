import chess
import pytest
from stockfish_evaluator import StockfishEvaluator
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
Move = chess_engine.Move

engine_path = "/Users/me/Downloads/Stockfish-sf_17.1/src/stockfish"

@pytest.fixture
def evaluator():
    evaluator = StockfishEvaluator(engine_path)
    yield evaluator
    evaluator.close()

@pytest.fixture
def game(evaluator):
    board = Board()

    player_1 = Player(Color.WHITE)
    player_2 = Player(Color.BLACK)

    return Game(player_1, player_2, board, evaluator)

def test_move_points(game):
    result = game.make_move("e2", "e4")

    assert result is True
    assert len(game.points_history) == 1
    assert game.total_points == game.points_history[0]
    assert game.total_points in (0, 10, 40, 75, 100)

def test_analysis_board_sync(game):
    assert game.make_move("e2", "e4") is True

    assert game.analysis_board.piece_at(chess.E2) is None
    assert game.analysis_board.piece_at(chess.E4) == chess.Piece(
        chess.PAWN, chess.WHITE
    )
    assert game.analysis_board.turn == chess.BLACK

def test_undo_move_points(game):
    initial_position = game.analysis_board.fen()

    assert game.make_move("e2", "e4") is True
    assert game.undo_move() is True

    assert game.total_points == 0
    assert game.points_history == []
    assert game.analysis_board.fen() == initial_position

def test_invalid_move_points(game):
    initial_position = game.analysis_board.fen()

    assert game.make_move("e2", "e5") is False

    assert game.total_points == 0
    assert game.points_history == []
    assert game.analysis_board.fen() == initial_position

def test_multiple_moves_points(game):
    assert game.make_move("e2", "e4") is True
    assert game.make_move("e7", "e5") is True

    assert len(game.points_history) == 2
    assert game.total_points == sum(game.points_history)
    assert game.analysis_board.turn == chess.WHITE

def test_undo_last_move_points(game):
    assert game.make_move("e2", "e4") is True

    first_points = game.total_points

    assert game.make_move("e7", "e5") is True
    assert game.undo_move() is True

    assert game.total_points == first_points
    assert game.points_history == [first_points]
    assert game.analysis_board.turn == chess.BLACK

def test_castling_points(game):
    moves = [
        ("e2", "e4"),
        ("e7", "e5"),
        ("g1", "f3"),
        ("b8", "c6"),
        ("f1", "c4"),
        ("g8", "f6"),
        ("e1", "g1")
    ]

    for start, target in moves:
        assert game.make_move(start, target) is True

    assert len(game.points_history) == 7
    assert game.total_points == sum(game.points_history)

def test_en_passant_points(game):
    moves = [
        ("e2", "e4"),
        ("a7", "a6"),
        ("e4", "e5"),
        ("d7", "d5"),
        ("e5", "d6")
    ]

    for start, target in moves:
        assert game.make_move(start, target) is True

    assert len(game.points_history) == 5
    assert game.total_points == sum(game.points_history)
    assert game.analysis_board.piece_at(chess.D5) is None
    assert game.analysis_board.piece_at(chess.D6) == chess.Piece(
        chess.PAWN, chess.WHITE
    )

def test_promotion_points(game):
    moves = [
        ("a2", "a4"),
        ("h7", "h5"),
        ("a4", "a5"),
        ("h5", "h4"),
        ("a5", "a6"),
        ("h4", "h3"),
        ("a6", "b7"),
        ("h3", "g2")
    ]

    for start, target in moves:
        assert game.make_move(start, target) is True

    assert game.make_move("b7", "a8", PieceType.QUEEN) is True

    assert len(game.points_history) == 9
    assert game.total_points == sum(game.points_history)
    assert game.analysis_board.piece_at(chess.A8) == chess.Piece(
        chess.QUEEN, chess.WHITE
    )

def test_undo_castling_points(game):
    moves = [
        ("e2", "e4"),
        ("e7", "e5"),
        ("g1", "f3"),
        ("b8", "c6"),
        ("f1", "c4"),
        ("g8", "f6")
    ]

    for start, target in moves:
        assert game.make_move(start, target) is True

    previous_position = game.analysis_board.fen()
    previous_points = game.total_points

    assert game.make_move("e1", "g1") is True
    assert game.undo_move() is True

    assert game.analysis_board.fen() == previous_position
    assert game.total_points == previous_points
    assert len(game.points_history) == 6

def test_undo_en_passant_points(game):
    moves = [
        ("e2", "e4"),
        ("a7", "a6"),
        ("e4", "e5"),
        ("d7", "d5")
    ]

    for start, target in moves:
        assert game.make_move(start, target) is True

    previous_position = game.analysis_board.fen()
    previous_points = game.total_points

    assert game.make_move("e5", "d6") is True
    assert game.undo_move() is True

    assert game.analysis_board.fen() == previous_position
    assert game.total_points == previous_points
    assert len(game.points_history) == 4

def test_undo_promotion_points(game):
    moves = [
        ("a2", "a4"),
        ("h7", "h5"),
        ("a4", "a5"),
        ("h5", "h4"),
        ("a5", "a6"),
        ("h4", "h3"),
        ("a6", "b7"),
        ("h3", "g2")
    ]

    for start, target in moves:
        assert game.make_move(start, target) is True

    previous_position = game.analysis_board.fen()
    previous_points = game.total_points

    assert game.make_move("b7", "a8", PieceType.QUEEN) is True
    assert game.undo_move() is True

    assert game.analysis_board.fen() == previous_position
    assert game.total_points == previous_points
    assert len(game.points_history) == 8

def test_stockfish_failure(game, monkeypatch):
    def failed_score(*args, **kwargs):
        raise chess.engine.EngineError("Stockfish unavailable")

    monkeypatch.setattr(
        game.evaluator,
        "score_move",
        failed_score
    )
    assert game.make_move("e2", "e4") is True

    assert game.total_points == 0
    assert game.points_history == [None]
    assert len(game.pending_scores) == 1
    assert len(game.move_history) == 1
    assert game.analysis_board.turn == chess.BLACK

    index, position, player_move = game.pending_scores[0]

    assert index == 0
    assert position.fen() == chess.Board().fen()
    assert player_move == chess.Move.from_uci("e2e4")

def test_pending_scores_recovery(game, monkeypatch):
    def failed_score(*args, **kwargs):
        raise chess.engine.EngineError("Stockfish unavailable")

    monkeypatch.setattr(
        game.evaluator,
        "score_move",
        failed_score
    )

    assert game.make_move("e2", "e4") is True
    assert game.points_history == [None]

    monkeypatch.setattr(
        game.evaluator,
        "score_move",
        lambda *args, **kwargs: 75
    )

    game.process_pending_scores()

    assert game.points_history == [75]
    assert game.total_points == 75
    assert game.pending_scores == []
    assert len(game.move_history) == 1

def test_undo_pending_score(game, monkeypatch):
    def failed_score(*args, **kwargs):
        raise chess.engine.EngineError("Stockfish unavailable")

    monkeypatch.setattr(
        game.evaluator,
        "score_move",
        failed_score
    )

    assert game.make_move("e2", "e4") is True
    assert len(game.pending_scores) == 1

    assert game.undo_move() is True

    assert game.pending_scores == []
    assert game.points_history == []
    assert game.total_points == 0
    assert game.move_history == []
    assert game.analysis_board.fen() == chess.Board().fen()

def test_automatic_score_recovery(game, monkeypatch):
    def failed_score(*args, **kwargs):
        raise chess.engine.EngineError("Stockfish unavailable")

    monkeypatch.setattr(
        game.evaluator,
        "score_move",
        failed_score
    )

    assert game.make_move("e2", "e4") is True

    monkeypatch.setattr(
        game.evaluator,
        "score_move",
        lambda *args, **kwargs: 75
    )

    assert game.make_move("e7", "e5") is True

    assert game.points_history == [75, 75]
    assert game.total_points == 150
    assert game.pending_scores == []
    assert len(game.move_history) == 2

    game.process_pending_scores()

    assert game.total_points == 150
    assert game.points_history == [75, 75]
    assert game.pending_scores == []

def test_multiple_pending_scores(game, monkeypatch):
    def failed_score(*args, **kwargs):
        raise chess.engine.EngineError("Stockfish unavailable")

    monkeypatch.setattr(
        game.evaluator,
        "score_move",
        failed_score
    )

    monkeypatch.setattr(
        game.evaluator,
        "restart",
        lambda: None
    )

    assert game.make_move("e2", "e4") is True
    assert game.make_move("e7", "e5") is True
    assert game.make_move("g1", "f3") is True

    assert game.points_history == [None, None, None]
    assert len(game.pending_scores) == 3
    assert game.total_points == 0

    def partial_recovery(board, player_move):
        if player_move == chess.Move.from_uci("e2e4"):
            return 75

        raise chess.engine.EngineError("Stockfish unavailable")

    monkeypatch.setattr(
        game.evaluator,
        "score_move",
        partial_recovery
    )

    game.process_pending_scores()

    assert game.total_points == 75
    assert game.points_history == [75, None, None]
    assert len(game.pending_scores) == 2

    monkeypatch.setattr(
        game.evaluator,
        "score_move",
        lambda *args, **kwargs: 40
    )

    game.process_pending_scores()

    assert game.points_history == [75, 40, 40]
    assert game.total_points == 155
    assert game.pending_scores == []





