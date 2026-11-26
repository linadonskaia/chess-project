import { useState, useRef } from 'react'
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
    const visiblePromotion =["queen", "rook", "bishop", "knight"]
    const [legalMoves, setLegalMoves] = useState([])
    const [selectedSquare, setSelectedSquare] = useState(null)
    const [pendingPromotion, setPendingPromotion] = useState(null)
    const [isLoading, setIsLoading] = useState(false)
    const [error, setError] = useState(null)
    const requestLock = useRef(false)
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
function updateGameState(gameData) {

    setBoard(gameData.board)
    setTotalPoints(gameData.total_points)
    setCurrentPlayer(gameData.current_player)
    setGameOver(gameData.game_over)
    setSelectedSquare(null)
    setLegalMoves([])
    setPendingPromotion(null)

}

  async function createGame(){
    if (requestLock.current){
        return}

    requestLock.current = true
    setIsLoading(true)
    setError(null)
    try {
    const response = await fetch('http://127.0.0.1:8000/game', {
      method: 'POST'
    })

    if (!response.ok) {
    throw new Error('Failed to create game')
    }
    const data = await response.json()
    const gameData = await getGame(data.game_id)
    setGameId(data.game_id)
    updateGameState(gameData)
    console.log(gameData)}

    catch (err) {
    setError(err.message)
    }

    finally {
        requestLock.current = false
        setIsLoading(false)
    }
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
async function handlePromotion(promotion){
    if (!pendingPromotion || !promotion || requestLock.current){
        return
    }
    requestLock.current = true
    setIsLoading(true)
    setError(null)
    try {
    const gameData = await makeMove(gameId, pendingPromotion.start, pendingPromotion.target, promotion)
    updateGameState(gameData)}
    catch (err) {
    setError(err.message)
}
    finally {
        requestLock.current = false
        setIsLoading(false)
    }

}

async function handleSquareClick(square) {
    if (!gameId || gameOver || pendingPromotion || requestLock.current) {
    return
    }
    requestLock.current = true
    setIsLoading(true)
    setError(null)
    try {
    if (selectedSquare && legalMoves.includes(square)) {
        const piece = board[selectedSquare]
        if (piece.type === "pawn" && (
            (piece.color === "white" && square[1] === "8") ||
            (piece.color === "black" && square[1] === "1")
            )) {
            setPendingPromotion({
            start: selectedSquare,
            target: square
            })
            return
        }
    const gameData = await makeMove(gameId, selectedSquare, square)
      updateGameState(gameData)
      return
    }
    if (!board[square]) {
      return
    }
    if (board[square].color !== currentPlayer) {
      return
    }
        setSelectedSquare(square)
        setLegalMoves([])
        const legalMove = await getLegalMoves(gameId, square)
        setLegalMoves(legalMove)

    }
    catch (err) {
    setError(err.message)
    }
    finally {
        requestLock.current = false
        setIsLoading(false)
    }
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
async function undoMove(id) {
      const response = await fetch(`http://127.0.0.1:8000/game/${id}/undo`, {
          method: 'POST'
      })
    if (!response.ok) {
        throw new Error('Failed to undo move')
    }

        const data = await response.json()
        return data

}
async function handleUndo() {
      if (!gameId || requestLock.current || gameOver || pendingPromotion){
          return
      }
      requestLock.current = true
      setIsLoading(true)
      setError(null)
      try {
      const gameData = await undoMove(gameId)
        updateGameState(gameData)
      }
      catch (err) {
        setError(err.message)
        }
      finally {
          requestLock.current = false
          setIsLoading(false)
      }

}

  return (
      <>
        <h1>Chess Flip</h1>
        <p>Total Points: {totalPoints} </p>
            <button
                type="button"
                className="newGame"
                onClick={createGame}
                disabled={isLoading}
            >
            New Game
        </button>
                <button
                    type = "button"
                    className= "undo"
                    onClick={handleUndo}
                    disabled={isLoading || !gameId || gameOver || !!pendingPromotion}
                    >
                Undo
                </button>
        <p>Game ID: {gameId}</p>
            {gameOver && (
                <div className="game-over">
                    Game Over
                </div>
                )
            }
            {error && (
                <div className = "error-message">
                    {error}
                </div>
                )
            }
            {pendingPromotion && (
                <div>
                    Choose promotion piece
                    {visiblePromotion.map((piece) => (
                    <button
                        key={piece}
                        onClick={() => handlePromotion(piece)}
                        disabled={isLoading}
                            >
                        {pieceSymbols[currentPlayer][piece]}
                    </button>
                ))}
            </div>
            )}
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
                disabled= {isLoading || !gameId || !!pendingPromotion || gameOver}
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