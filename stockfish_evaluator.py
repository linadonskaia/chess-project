import chess
import chess.engine
from threading import RLock


class StockfishEvaluator:
    def __init__(self, engine_path):
        self.engine_path = engine_path
        self.lock = RLock()
        self.engine = chess.engine.SimpleEngine.popen_uci(self.engine_path)

    def close(self):
        with self.lock:
            self.engine.quit()

    def restart(self):
        with self.lock:
            self.engine.close()
            self.engine = chess.engine.SimpleEngine.popen_uci(
                self.engine_path
            )

    def analyze_position(self, board, depth=12):
        with self.lock:
            return self.engine.analyse(
                board,
                chess.engine.Limit(depth=depth)
            )

    def get_best_move(self, board):
        result = self.analyze_position(board)
        return result["pv"][0]

    def get_score(self, board):
        result = self.analyze_position(board)
        score = result["score"].pov(board.turn)
        return score.score(mate_score=100000)

    def evaluate_move(self, board, player_move):
        with self.lock:
            player_color = board.turn
            best_result = self.analyze_position(board)
            best_score = best_result["score"].pov(player_color)

            player_result = self.engine.analyse(
                board,
                chess.engine.Limit(depth=12),
                root_moves=[player_move]
            )
            player_score = player_result["score"].pov(player_color)

            best_cp = best_score.score(mate_score=100000)
            player_cp = player_score.score(mate_score=100000)

            loss = max(0, best_cp - player_cp)
            return loss

    def calculate_points(self, loss):
        if loss <= 15:
            return 100
        elif loss <= 40:
            return 75
        elif loss <= 100:
            return 40
        elif loss <= 200:
            return 10
        else:
            return 0

    def score_move(self, board, player_move):
        loss = self.evaluate_move(board, player_move)
        points = self.calculate_points(loss)
        return points

