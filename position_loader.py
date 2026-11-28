import chess
from chess_engine import Board, Piece, Color, PieceType, Move, Player, Game

def load_position(fen: str):
    source_board = chess.Board(fen)
    if not source_board.is_valid():
        raise ValueError("Invalid chess position")
    board = Board()
    board.matrix = [[None for _ in range(8)] for _ in range(8)]
    piece_types = {
        chess.PAWN: PieceType.PAWN,
        chess.KNIGHT: PieceType.KNIGHT,
        chess.BISHOP: PieceType.BISHOP,
        chess.ROOK: PieceType.ROOK,
        chess.QUEEN: PieceType.QUEEN,
        chess.KING: PieceType.KING
    }
    colors = {
        chess.WHITE: Color.WHITE,
        chess.BLACK: Color.BLACK
    }
    for square, piece in source_board.piece_map().items():
        position = chess.square_name(square)

        board.set_cell(
            position,
            Piece (
                colors[piece.color],
                piece_types[piece.piece_type],
                position
            )
        )

    board.castling_rights = {
        "white_short": source_board.has_kingside_castling_rights(chess.WHITE),
        "white_long": source_board.has_queenside_castling_rights(chess.WHITE),
        "black_short": source_board.has_kingside_castling_rights(chess.BLACK),
        "black_long": source_board.has_queenside_castling_rights(chess.BLACK)
    }
    current_color = colors[source_board.turn]

    if source_board.ep_square is not None:
        target = chess.square_name(source_board.ep_square)

        if current_color == Color.WHITE:
            enemy_start = target[0] + "7"
            enemy_end = target[0] + "5"
            enemy_color = Color.BLACK
        else:
            enemy_start = target[0] + "2"
            enemy_end = target[0] + "4"
            enemy_color = Color.WHITE

        enemy_piece = board.get_cell(enemy_end)

        board.initial_move = Move(
            Player(enemy_color),
            enemy_start,
            enemy_end,
            None,
            enemy_piece
        )

    return board, source_board, current_color

def create_game_from_fen(fen: str, evaluator=None):
    board, source_board, current_color = load_position(fen)

    game = Game(
        Player(Color.WHITE),
        Player(Color.BLACK),
        board,
        evaluator
    )
    game.current_player = (
        game.player_1 if current_color == Color.WHITE
        else game.player_2
    )

    if evaluator is not None:
        game.analysis_board = source_board

    game.game_over = game.is_game_over()

    return game










