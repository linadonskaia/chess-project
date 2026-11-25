import { useState } from 'react'
import './App.css'

function App() {
  const [totalPoints, setTotalPoints] = useState(0)
  const [board, setBoard] = useState({})
  const [gameId, setGameId] = useState(null)
  const [currentPlayer, setCurrentPlayer] = useState("white")
  const [gameOver, setGameOver] = useState(false)
  const files = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
  const ranks = [8, 7, 6, 5, 4, 3, 2, 1]
  const reversedFiles = [...files].reverse()
  const reversedRanks = [...ranks].reverse()
  const visibleFiles = currentPlayer === "white" ? files : reversedFiles
  const visibleRanks = currentPlayer === "white" ? ranks : reversedRanks
  const squares = visibleRanks.map(rank =>
      visibleFiles.map(file => file + rank)
  )
  const [legalMoves, setLegalMoves] = useState([])
  const [selectedSquare, setSelectedSquare] = useState(null)

  const pieceSymbols = {
    white: {
        king: "♔",
        queen: "♕",
        rook: "♖",
        bishop: "♗",
        knight: "♘",
        pawn: "♙"
    },
    black: {
        king: "♚",
        queen: "♛",
        rook: "♜",
        bishop: "♝",
        knight: "♞",
        pawn: "♟"
    }
}

  async function createGame(){
    const response = await fetch('http://127.0.0.1:8000/game', {
      method: 'POST'
    })

    if (!response.ok) {
    throw new Error('Failed to create game')
}
    const data = await response.json()
    setGameId(data.game_id)

    const gameData = await getGame(data.game_id)
    setBoard(gameData.board)
    setTotalPoints(gameData.total_points)
    setCurrentPlayer(gameData.current_player)
    setGameOver(gameData.game_over)
    console.log(gameData)
  }

  async function getGame(id) {
  const response = await fetch(`http://127.0.0.1:8000/game/${id}`, {
      method: 'GET'
    })

    if (!response.ok) {
    throw new Error('Failed to get game')
}
    const data = await response.json()
    return data

}
  async function getLegalMoves(id, square) {
  const response = await fetch(`http://127.0.0.1:8000/game/${id}/legal-moves/${square}`,{
    method: 'GET'
  })
    if (!response.ok) {
      throw new Error('Failed to get legal moves')
    }

    const data = await response.json()
    return data.legal_moves

}

async function handleSquareClick(square) {
    if (!gameId || gameOver) {
    return
    }
    if (selectedSquare && legalMoves.includes(square)) {
    const gameData = await makeMove(gameId, selectedSquare, square)
      setBoard(gameData.board)
    setTotalPoints(gameData.total_points)
    setCurrentPlayer(gameData.current_player)
    setGameOver(gameData.game_over)
      setSelectedSquare(null)
      setLegalMoves([])
      return
    }
    if (!board[square]) {
      return
    }
    if (board[square].color !== currentPlayer) {
      return
    }
    setSelectedSquare(square)
  const legalMove = await getLegalMoves(gameId, square)
  setLegalMoves(legalMove)

    console.log(square, legalMove)
}
  async function makeMove(id, start, target, promotion = null) {
    const response = await fetch(`http://127.0.0.1:8000/game/${id}/move`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({start, target, promotion})
    })

    if (!response.ok) {
        throw new Error('Failed to make move')
    }

    const data = await response.json()
    return data
}


  return (
      <>
        <h1>Chess Flip</h1>
        <p>Total Points: {totalPoints} </p>
        <button
    type="button"
    className="newGame"
    onClick={createGame}

  >
      New Game
  </button>
        <p>Game ID: {gameId}</p>
        {squares.map((row,rowIndex) => (
    <div className="board-row" key={row[0]}>
        {row.map((square, colIndex) => (
            <button
                className={((rowIndex + colIndex) % 2 === 0
                    ? "square light"
                    : "square dark")
                + (square === selectedSquare ? " selected" : "")
                    + (legalMoves.includes(square) ? " legal" : "")
            }
                key={square}
                onClick={() => handleSquareClick(square)}
            >
              {pieceSymbols[board[square]?.color]?.[board[square]?.type]}

            </button>
        ))}
    </div>
        ))}
        </>
    )
  }


export default App