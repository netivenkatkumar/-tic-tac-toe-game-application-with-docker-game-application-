from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

board = [""] * 9
current_player = "X"


def check_winner():
    winning_combinations = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combination in winning_combinations:
        a, b, c = combination

        if board[a] and board[a] == board[b] == board[c]:
            return board[a]

    if "" not in board:
        return "Draw"

    return None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/move", methods=["POST"])
def move():
    global current_player

    data = request.json
    position = data.get("position")

    if board[position] != "":
        return jsonify({
            "error": "Position already occupied"
        }), 400

    board[position] = current_player

    winner = check_winner()

    if winner:
        return jsonify({
            "board": board,
            "winner": winner,
            "current_player": current_player
        })

    current_player = "O" if current_player == "X" else "X"

    return jsonify({
        "board": board,
        "winner": None,
        "current_player": current_player
    })


@app.route("/reset", methods=["POST"])
def reset():
    global board, current_player

    board = [""] * 9
    current_player = "X"

    return jsonify({
        "message": "Game reset",
        "board": board,
        "current_player": current_player
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )