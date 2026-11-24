

import chess
from stockfish_evaluator import StockfishEvaluator
import chess.engine

engine_path = "/Users/me/Downloads/Stockfish-sf_17.1/src/stockfish"

board = chess.Board()
board.push_uci("e2e4")
player_move = chess.Move.from_uci("a7a6")

with chess.engine.SimpleEngine.popen_uci(engine_path) as engine:
    engine.configure({"Threads": 1})

    results = engine.analyse(
        board,
        chess.engine.Limit(depth=12),
        multipv=board.legal_moves.count()
    )

    player_color = board.turn

    best = results[0]

    played = next(
        result
        for result in results
        if result["pv"][0] == player_move
    )

    print("Лучший ход:", best["pv"][0].uci())
    print("Ход игрока:", player_move.uci())
    print("Оценка лучшего:", best["score"].pov(player_color))
    print("Оценка игрока:", played["score"].pov(player_color))

