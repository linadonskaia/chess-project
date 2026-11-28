from fastapi.testclient import TestClient
from api import app, games
from concurrent.futures import ThreadPoolExecutor
import chess.engine
import pytest

@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_create_game(client):
    response = client.post("/game")
    assert response.status_code == 201

    data = response.json()
    assert data["status"] == "created"
    assert data["game_id"] is not None

def test_get_game(client):
    response = client.post("/game")
    game_id = response.json()["game_id"]
    response = client.get(f"/game/{game_id}")

    assert response.status_code == 200
    assert response.json()["game_id"] == game_id
    assert response.json()["total_points"] == 0
    assert response.json()["current_player"] == "white"
    assert response.json()["game_over"] == False

def test_make_move(client):
    response = client.post("/game")
    game_id = response.json()["game_id"]
    response = client.post(
        f"/game/{game_id}/move",
        json={"start": "e2", "target": "e4"}
    )

    assert response.status_code == 200
    assert response.json()["current_player"] == "black"
    assert response.json()["board"]["e2"] is None
    assert response.json()["board"][ "e4"] == {"type": "pawn", "color": "white"}
    assert response.json()["total_points"] in (0,10,40,75,100)

def test_invalid_move(client):
    game_id = client.post("/game").json()["game_id"]

    before = client.get(f"/game/{game_id}").json()

    response = client.post(
        f"/game/{game_id}/move",
        json={"start": "e2", "target": "e5"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid move"

    after = client.get(f"/game/{game_id}").json()

    assert before == after

def test_game_not_found(client):
    response = client.get("/game/unknown")

    assert response.status_code == 404
    assert response.json()["detail"] == "Game not found"

def test_move_game_not_found(client):
    response = client.post(
        "/game/unknown/move",
        json={"start": "e2", "target": "e4"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Game not found"

def test_independent_games(client):
    game_id_1 = client.post("/game").json()["game_id"]
    game_id_2 = client.post("/game").json()["game_id"]

    assert game_id_1 != game_id_2

    before = client.get(f"/game/{game_id_2}").json()

    response = client.post(
        f"/game/{game_id_1}/move",
        json={"start": "e2", "target": "e4"}
    )

    assert response.status_code == 200

    after = client.get(f"/game/{game_id_2}").json()

    assert before == after

def test_missing_field(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.post(
        f"/game/{game_id}/move",
        json={"start": "e2"}
    )

    assert response.status_code == 422

def test_extra_field(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.post(
        f"/game/{game_id}/move",
        json={
            "start": "e2",
            "target": "e4",
            "points": 1000
        }
    )

    assert response.status_code == 422

def test_invalid_promotion(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.post(
        f"/game/{game_id}/move",
        json={
            "start": "e2",
            "target": "e4",
            "promotion": "king"
        }
    )

    assert response.status_code == 422

def test_concurrent_moves(client):
    game_id = client.post("/game").json()["game_id"]

    def send_move():
        return client.post(
            f"/game/{game_id}/move",
            json={"start": "e2", "target": "e4"}
        )

    with ThreadPoolExecutor(max_workers=2) as executor:
        future_1 = executor.submit(send_move)
        future_2 = executor.submit(send_move)

        response_1 = future_1.result()
        response_2 = future_2.result()

    statuses = sorted([
        response_1.status_code,
        response_2.status_code
    ])

    assert statuses == [200, 400]

    data = client.get(f"/game/{game_id}").json()

    assert data["current_player"] == "black"
    assert data["board"]["e2"] is None
    assert data["board"]["e4"] == {
        "type": "pawn",
        "color": "white"
    }
    assert data["total_points"] in (0, 10, 40, 75, 100)

def test_concurrent_games(client):
    game_id_1 = client.post("/game").json()["game_id"]
    game_id_2 = client.post("/game").json()["game_id"]

    def send_move(game_id, start, target):
        return client.post(
            f"/game/{game_id}/move",
            json={"start": start, "target": target}
        )

    with ThreadPoolExecutor(max_workers=2) as executor:
        future_1 = executor.submit(
            send_move, game_id_1, "e2", "e4"
        )
        future_2 = executor.submit(
            send_move, game_id_2, "d2", "d4"
        )

        response_1 = future_1.result()
        response_2 = future_2.result()

    assert response_1.status_code == 200
    assert response_2.status_code == 200

    data_1 = response_1.json()
    data_2 = response_2.json()

    assert data_1["current_player"] == "black"
    assert data_2["current_player"] == "black"

    assert data_1["board"]["e2"] is None
    assert data_2["board"]["d2"] is None

    assert data_1["board"]["d4"] is None
    assert data_2["board"]["e4"] is None

    assert data_1["total_points"] in (0, 10, 40, 75, 100)
    assert data_2["total_points"] in (0, 10, 40, 75, 100)

def test_undo_move(client):
    game_id = client.post("/game").json()["game_id"]

    before = client.get(f"/game/{game_id}").json()

    response = client.post(
        f"/game/{game_id}/move",
        json={"start": "e2", "target": "e4"}
    )

    assert response.status_code == 200

    response = client.post(f"/game/{game_id}/undo")

    assert response.status_code == 200
    assert response.json() == before

def test_undo_empty_history(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.post(f"/game/{game_id}/undo")

    assert response.status_code == 400
    assert response.json()["detail"] == "No moves to undo"

def test_undo_after_game_over(client):
    game_id = client.post("/game").json()["game_id"]

    moves = [
        ("f2", "f3"),
        ("e7", "e5"),
        ("g2", "g4"),
        ("d8", "h4")
    ]

    for start, target in moves:
        response = client.post(
            f"/game/{game_id}/move",
            json={"start": start, "target": target}
        )
        assert response.status_code == 200

    before = client.get(f"/game/{game_id}").json()
    assert before["game_over"] is True

    response = client.post(f"/game/{game_id}/undo")
    assert response.status_code == 400

    after = client.get(f"/game/{game_id}").json()
    assert before == after

def test_undo_game_not_found(client):
    response = client.post("/game/unknown/undo")

    assert response.status_code == 404
    assert response.json()["detail"] == "Game not found"

def test_delete_game(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.delete(f"/game/{game_id}")

    print(response.json())

    assert response.status_code == 200
    assert response.json()["status"] == "deleted"

    response = client.get(f"/game/{game_id}")

    assert response.status_code == 404


def test_delete_game_twice(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.delete(f"/game/{game_id}")
    assert response.status_code == 200

    response = client.delete(f"/game/{game_id}")
    assert response.status_code == 404

def test_deleted_game_operations(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.delete(f"/game/{game_id}")
    assert response.status_code == 200

    response = client.post(
        f"/game/{game_id}/move",
        json={"start": "e2", "target": "e4"}
    )

    assert response.status_code == 404

    response = client.post(f"/game/{game_id}/undo")

    assert response.status_code == 404

def test_concurrent_delete(client):
    game_id = client.post("/game").json()["game_id"]

    def delete():
        return client.delete(f"/game/{game_id}")

    with ThreadPoolExecutor(max_workers=2) as executor:
        future_1 = executor.submit(delete)
        future_2 = executor.submit(delete)

        response_1 = future_1.result()
        response_2 = future_2.result()

    statuses = sorted([
        response_1.status_code,
        response_2.status_code
    ])

    assert statuses == [200, 404]

    response = client.get(f"/game/{game_id}")
    assert response.status_code == 404

def test_retry_no_pending_scores(client):
    game_id = client.post("/game").json()["game_id"]

    before = client.get(f"/game/{game_id}").json()

    response = client.post(f"/game/{game_id}/retry-scores")

    assert response.status_code == 200
    assert response.json()["pending_scores"] == 0
    assert response.json() == before

def test_retry_scores_game_not_found(client):
    response = client.post("/game/unknown/retry-scores")

    assert response.status_code == 404
    assert response.json()["detail"] == "Game not found"

def test_retry_scores_recovery(client, monkeypatch):
    game_id = client.post("/game").json()["game_id"]

    def failed_score(*args, **kwargs):
        raise chess.engine.EngineError("Stockfish unavailable")

    monkeypatch.setattr(
        app.state.evaluator, "score_move", failed_score
    )

    response = client.post(
        f"/game/{game_id}/move",
        json={"start": "e2", "target": "e4"}
    )

    assert response.status_code == 200
    assert response.json()["pending_scores"] == 1
    assert response.json()["total_points"] == 0

    monkeypatch.setattr(
        app.state.evaluator, "score_move",
        lambda *args, **kwargs: 75
    )

    response = client.post(f"/game/{game_id}/retry-scores")

    assert response.status_code == 200
    assert response.json()["pending_scores"] == 0
    assert response.json()["total_points"] == 75
    assert response.json()["current_player"] == "black"

def test_retry_scores_no_duplicates(client, monkeypatch):
    game_id = client.post("/game").json()["game_id"]

    def failed_score(*args, **kwargs):
        raise chess.engine.EngineError("Stockfish unavailable")

    monkeypatch.setattr(
        app.state.evaluator, "score_move", failed_score
    )

    response = client.post(
        f"/game/{game_id}/move",
        json={"start": "e2", "target": "e4"}
    )

    assert response.status_code == 200
    assert response.json()["pending_scores"] == 1

    monkeypatch.setattr(
        app.state.evaluator, "score_move",
        lambda *args, **kwargs: 75
    )

    for _ in range(3):
        response = client.post(f"/game/{game_id}/retry-scores")

        assert response.status_code == 200
        assert response.json()["total_points"] == 75
        assert response.json()["pending_scores"] == 0

def test_legal_pawn_moves(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.get(
        f"/game/{game_id}/legal-moves/e2"
    )

    assert response.status_code == 200
    assert response.json()["start"] == "e2"
    assert set(response.json()["legal_moves"]) == {"e3", "e4"}

def test_legal_knight_moves(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.get(
        f"/game/{game_id}/legal-moves/g1"
    )

    assert response.status_code == 200
    assert set(response.json()["legal_moves"]) == {"f3", "h3"}

def test_blocked_piece(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.get(
        f"/game/{game_id}/legal-moves/a1"
    )

    assert response.status_code == 200
    assert response.json()["legal_moves"] == []

def test_enemy_piece_legal_moves(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.get(
        f"/game/{game_id}/legal-moves/e7"
    )

    assert response.status_code == 200
    assert response.json()["legal_moves"] == []

def test_empty_cell_legal_moves(client):
    game_id = client.post("/game").json()["game_id"]

    response = client.get(
        f"/game/{game_id}/legal-moves/e4"
    )

    assert response.status_code == 200
    assert response.json()["legal_moves"] == []

def test_legal_castling(client):
    game_id = client.post("/game").json()["game_id"]

    moves = [
        ("e2", "e4"),
        ("e7", "e5"),
        ("g1", "f3"),
        ("b8", "c6"),
        ("f1", "c4"),
        ("g8", "f6")
    ]

    for start, target in moves:
        response = client.post(
            f"/game/{game_id}/move",
            json={"start": start, "target": target}
        )
        assert response.status_code == 200

    response = client.get(
        f"/game/{game_id}/legal-moves/e1"
    )

    assert response.status_code == 200
    assert "g1" in response.json()["legal_moves"]

def test_legal_en_passant(client):
    game_id = client.post("/game").json()["game_id"]

    moves = [
        ("e2", "e4"),
        ("a7", "a6"),
        ("e4", "e5"),
        ("d7", "d5")
    ]

    for start, target in moves:
        response = client.post(
            f"/game/{game_id}/move",
            json={"start": start, "target": target}
        )
        assert response.status_code == 200

    response = client.get(
        f"/game/{game_id}/legal-moves/e5"
    )

    assert response.status_code == 200
    assert set(response.json()["legal_moves"]) == {"e6", "d6"}

def test_invalid_legal_moves_coordinates(client):
    game_id = client.post("/game").json()["game_id"]

    for coordinate in ("z9", "e", "e0", "e22", "abc"):
        response = client.get(
            f"/game/{game_id}/legal-moves/{coordinate}"
        )

        assert response.status_code == 200
        assert response.json()["legal_moves"] == []

def test_legal_moves_game_not_found(client):
    response = client.get(
        "/game/unknown/ legal-moves/e2".replace(" ", "")
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Game not found"


def test_legal_promotion(client):
    game_id = client.post("/game").json()["game_id"]

    moves = [
        ("a2", "a4"), ("h7", "h5"),
        ("a4", "a5"), ("h5", "h4"),
        ("a5", "a6"), ("h4", "h3"),
        ("a6", "b7"), ("h3", "g2")
    ]

    for start, target in moves:
        response = client.post(
            f"/game/{game_id}/move",
            json={"start": start, "target": target}
        )
        assert response.status_code == 200

    response = client.get(
        f"/game/{game_id}/legal-moves/b7"
    )

    assert response.status_code == 200
    assert "a8" in response.json()["legal_moves"]


def test_legal_moves_in_check(client):
    game_id = client.post("/game").json()["game_id"]

    moves = [
        ("f2", "f3"),
        ("e7", "e5"),
        ("a2", "a3"),
        ("d8", "h4")
    ]

    for start, target in moves:
        response = client.post(
            f"/game/{game_id}/move",
            json={"start": start, "target": target}
        )
        assert response.status_code == 200

    response = client.get(
        f"/game/{game_id}/legal-moves/a3"
    )

    assert response.status_code == 200
    assert response.json()["legal_moves"] == []


def test_legal_moves_no_state_changes(client):
    game_id = client.post("/game").json()["game_id"]

    before = client.get(f"/game/{game_id}").json()

    for coordinate in ("e2", "g1", "a1", "e7", "e4"):
        response = client.get(
            f"/game/{game_id}/legal-moves/{coordinate}"
        )
        assert response.status_code == 200

    after = client.get(f"/game/{game_id}").json()

    assert before == after

def test_cors_allowed_origin(client):
    response = client.options(
        "/game",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "POST"
        }
    )

    assert response.status_code == 200
    assert response.headers[
        "access-control-allow-origin"
    ] == "http://localhost:5173"

def test_lifespan_clears_games():
    with TestClient(app) as test_client:
        response = test_client.post("/game")
        game_id = response.json()["game_id"]

        assert game_id in games

    assert len(games) == 0

def test_get_levels(client):
    response = client.get("/levels")

    assert response.status_code == 200

    levels = response.json()

    assert len(levels) == 5

    assert {level["id"] for level in levels} == {
        "classic",
        "castling",
        "en_passant",
        "promotion",
        "checkmate"
    }

    for level in levels:
        assert level["name"]
        assert level["description"]
        assert "fen" not in level
def test_create_game_with_level(client):
    response = client.post("/game?level_id=promotion")

    assert response.status_code == 201

    game_id = response.json()["game_id"]

    response = client.get(f"/game/{game_id}")

    assert response.status_code == 200

    game = response.json()

    assert game["board"]["a7"] == {
        "type": "pawn",
        "color": "white"
    }

    assert game["board"]["a8"] is None
    assert game["current_player"] == "white"
    assert game["total_points"] == 0
    assert game["game_over"] is False

def test_create_game_with_invalid_level(client):
    response = client.post("/game?level_id=unknown")

    assert response.status_code == 404
    assert response.json()["detail"] == "Level not found"
