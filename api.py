from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from typing import Optional, Literal
from stockfish_evaluator import StockfishEvaluator
from chess_engine import Game, Board, Player, PieceType, Color
from uuid import uuid4
from threading import RLock
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from levels import LEVELS
from position_loader import create_game_from_fen
import os

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.evaluator = StockfishEvaluator(engine_path)

    try:
        yield
    finally:
        games.clear()
        app.state.evaluator.close()

app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_methods=["*"],
    allow_headers=["*"]
)
games = {}
engine_path = os.getenv("STOCKFISH_PATH", "stockfish")
lock = RLock()

def serialize_board(board: Board):
    result = {}
    for x_index in range(8):
        for y_index in range(8):
            coordinate = board.gen_coordinate(x_index, y_index)
            piece = board.get_cell(coordinate)
            if piece is None:
                result[coordinate] = None
            else:
                result[coordinate] = {"type": piece.piece_type.name.lower(), "color": piece.color.name.lower()}
    return result

class MoveRequest(BaseModel):
    start: str
    target: str
    model_config = ConfigDict(extra="forbid")
    promotion: Optional[Literal["queen", "rook", "bishop", "knight"]] = None

def serialize_game(game: Game, game_id: str):
    with game.lock:
        game_attributes = {"game_id": game_id,
                "total_points": game.total_points,
                "game_over": game.game_over,
                "current_player": game.current_player.color.name.lower(),
                "board": serialize_board(game.board),
                "pending_scores": len(game.pending_scores)
                }
        return game_attributes


@app.post("/game/{game_id}/move")
def make_move(move: MoveRequest, game_id: str):
    game = games.get(game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")

    with game.lock:
        if games.get(game_id) is not game:
            raise HTTPException(status_code=404, detail="Game not found")

        if move.promotion is None:
            promotion_piece_type = None
        else:
            promotion_piece_type = PieceType[move.promotion.upper()]

        result = game.make_move(move.start,
                                move.target,
                                promotion_piece_type)
        if not result:
            raise HTTPException(status_code=400, detail="Invalid move")

        return serialize_game(game, game_id)

@app.get("/levels")
def get_levels():
    return [
        {
            "id": level_id,
            "name": level["name"],
            "description": level["description"]
        }
        for level_id, level in LEVELS.items()
    ]

@app.post("/game", status_code=201)
def create_game(level_id: str = "classic"):
    level = LEVELS.get(level_id)

    if level is None:
        raise HTTPException(
            status_code=404,
            detail="Level not found"
        )

    game = create_game_from_fen(
        level["fen"],
        app.state.evaluator
    )

    game_id = str(uuid4())
    games[game_id] = game
    return {"status": "created", "game_id": game_id}

@app.get("/game/{game_id}")
def get_game(game_id: str):
    game = games.get(game_id)

    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")

    with game.lock:
        if games.get(game_id) is not game:
            raise HTTPException(status_code=404, detail="Game not found")

        return serialize_game(game, game_id)

@app.post("/game/{game_id}/undo")
def undo_move(game_id: str):
    game = games.get(game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")

    with game.lock:

        if games.get(game_id) is not game:
            raise HTTPException(status_code=404, detail="Game not found")

        undo_game = game.undo_move()
        if undo_game is False:
            raise HTTPException(status_code=400, detail="No moves to undo")
        return serialize_game(game, game_id)

@app.delete("/game/{game_id}")
def delete_game(game_id: str):
    game = games.get(game_id, None)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    with game.lock:
        if games.pop(game_id, None) is None:
            raise HTTPException(status_code=404, detail="Game not found")

        return {"status": "deleted"}

@app.post("/game/{game_id}/retry-scores")
def retry_scores(game_id: str):
    game = games.get(game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    with game.lock:
        if games.get(game_id) is not game:
            raise HTTPException(status_code=404, detail="Game not found")

        game.process_pending_scores()

        return serialize_game(game, game_id)

@app.get("/game/{game_id}/legal-moves/{start}")
def get_legal_moves(game_id: str, start: str):
    game = games.get(game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found")
    with game.lock:
        if games.get(game_id) is not game:
            raise HTTPException(status_code=404, detail="Game not found")

        legal_moves = game.get_legal_moves(start)

        return {"start": start, "legal_moves": legal_moves}



