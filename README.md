# 🎮 Python Tic Tac Toe Game with Docker

> A simple **Flask-based Tic Tac Toe** web application that demonstrates how to **containerize a Python application using Docker**.



# 📚 Project Overview

This project covers:

- 🐍 Python Flask Application
- 🌐 HTML, CSS & JavaScript Frontend
- 🐳 Docker Containerization
- 🚀 Running the application locally and inside Docker

---

# 📁 Project Folder Structure

```text
tic-tac-toe-python/
│
├── app.py
├── requirements.txt
├── Dockerfile
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

---

# 🐍 Step 1: Create `app.py`

```python
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

board = [""] * 9
current_player = "X"

def check_winner():
    winning_combinations = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,4,8],
        [2,4,6]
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
```

---

# 📦 Step 2: Create `requirements.txt`

```text
Flask==3.1.1
```

---

# 🌐 Step 3: Create `templates/index.html`

```html
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Python Tic Tac Toe</title>

<link rel="stylesheet"
href="{{ url_for('static', filename='style.css') }}">

</head>

<body>

<div class="game-container">

<h1>🎮 Tic Tac Toe</h1>

<p id="status">
Player X's Turn
</p>

<div class="board">

<button class="cell" data-index="0"></button>
<button class="cell" data-index="1"></button>
<button class="cell" data-index="2"></button>

<button class="cell" data-index="3"></button>
<button class="cell" data-index="4"></button>
<button class="cell" data-index="5"></button>

<button class="cell" data-index="6"></button>
<button class="cell" data-index="7"></button>
<button class="cell" data-index="8"></button>

</div>

<button id="resetButton">
🔄 Reset Game
</button>

</div>

<script src="{{ url_for('static', filename='script.js') }}">
</script>

</body>

</html>
```

---

# 🎨 Step 4: Create `static/style.css`

> Create your preferred CSS styling for the Tic Tac Toe board.

Example:

```css
body{
    font-family: Arial;
    text-align:center;
}

.board{
    display:grid;
    grid-template-columns:repeat(3,100px);
    gap:10px;
    justify-content:center;
}

.cell{
    width:100px;
    height:100px;
    font-size:32px;
}
```

---

# ⚙️ Step 5: Create `static/script.js`

```javascript
const cells = document.querySelectorAll(".cell");
const statusText = document.getElementById("status");
const resetButton = document.getElementById("resetButton");

let gameOver = false;

cells.forEach(cell => {

    cell.addEventListener("click", async () => {

        if (gameOver || cell.textContent !== "") return;

        const position = Number(cell.dataset.index);

        const response = await fetch("/move", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                position: position
            })
        });

        const data = await response.json();

        if (data.error) {
            alert(data.error);
            return;
        }

        updateBoard(data.board);

        if (data.winner) {

            gameOver = true;

            if (data.winner === "Draw") {
                statusText.textContent = "🤝 Game Draw!";
            } else {
                statusText.textContent =
                `🎉 Player ${data.winner} Wins!`;
            }

        } else {

            statusText.textContent =
            `Player ${data.current_player}'s Turn`;

        }

    });

});

function updateBoard(board){

    cells.forEach((cell,index)=>{
        cell.textContent=board[index];
    });

}

resetButton.addEventListener("click",async()=>{

    const response=await fetch("/reset",{
        method:"POST"
    });

    const data=await response.json();

    updateBoard(data.board);

    gameOver=false;

    statusText.textContent=
    `Player ${data.current_player}'s Turn`;

});
```

---

# 🐳 Step 6: Create `Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python","app.py"]
```

---

# 📂 Step 7: Create Project Folder

### 🖥️ Linux / macOS

```bash
mkdir tic-tac-toe-python
cd tic-tac-toe-python
ls
```

### 🖥️ Windows PowerShell

```powershell
mkdir tic-tac-toe-python

cd tic-tac-toe-python

dir
```

---

# 🧪 Step 8: Test Application Without Docker

## ✅ Check Python Version

```bash
python --version
```

---

## 🏗️ Create Virtual Environment

```bash
python -m venv venv
```

---

## ▶️ Activate Virtual Environment

### Windows

```powershell
.\venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 📥 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Flask Application

```bash
python app.py
```

---

# 🐳 Step 9: Build Docker Image

```bash
docker build -t tic-tac-toe-python:v1 .
```

---

# 🔍 Step 10: Verify Docker Image

```bash
docker images
```

Expected Output

```text
REPOSITORY             TAG      IMAGE ID
tic-tac-toe-python     v1       xxxxxxxxx
```

---

# 🚀 Step 11: Run Docker Container

> **Note:** Do **not** add `.` at the end of the `docker run` command.

```bash
docker run -d \
-p 5000:5000 \
--name tic-tac-toe-app \
tic-tac-toe-python:v1
```

### Windows PowerShell

```powershell
docker run -d -p 5000:5000 --name tic-tac-toe-app tic-tac-toe-python:v1
```

---

# 🔍 Step 12: Verify Running Container

```bash
docker ps
```

Expected Output

```text
CONTAINER ID
IMAGE
STATUS
PORTS
NAMES
```

---

# 🌐 Step 13: Open Application

Open your browser and visit:

```text
http://localhost:5000
```

---

# 📜 Step 14: View Container Logs

```bash
docker logs tic-tac-toe-app
```

---

# ⏹️ Step 15: Stop Docker Container

```bash
docker stop tic-tac-toe-app
```

---

# ▶️ Step 16: Start Docker Container

```bash
docker start tic-tac-toe-app
```

---

# 🧹 Optional Docker Commands

## Remove Container

```bash
docker rm tic-tac-toe-app
```

---

## Remove Docker Image

```bash
docker rmi tic-tac-toe-python:v1
```

---

# 🎯 Workflow Summary

```text
👨‍💻 Write Flask Application
        │
        ▼
📦 Install Dependencies
        │
        ▼
🧪 Test Application Locally
        │
        ▼
🐳 Create Dockerfile
        │
        ▼
🏗️ Build Docker Image
        │
        ▼
🚀 Run Docker Container
        │
        ▼
🌐 Access Application
        │
        ▼
📜 View Logs
        │
        ▼
⏹️ Stop / ▶️ Start Container
```

---

# 🛠️ Technologies Used

| Logo | Technology |
|------|------------|
| 🐍 | Python 3.11 |
| 🌶️ | Flask 3.1.1 |
| 🌐 | HTML5 |
| 🎨 | CSS3 |
| ⚡ | JavaScript |
| 🐳 | Docker |
| 💻 | PowerShell / Bash |

---

# ✅ Learning Outcomes

After completing this project, you will understand how to:

- ✅ Build a Flask web application
- ✅ Create a Dockerfile
- ✅ Build a Docker image
- ✅ Run a Docker container
- ✅ Expose application ports
- ✅ View Docker logs
- ✅ Manage Docker containers
- ✅ Deploy Python applications consistently across environments

---

## 🎉 Congratulations!

You have successfully containerized a **Python Tic Tac Toe Game** using **Docker**.