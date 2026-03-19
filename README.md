# Dodger Game 🎮  

<p align="center">
    <img src="screenshots/dodger.gif" width="500">
</p>  

## 🧠 About the Project  
Dodger is a fast-paced arcade-style survival game built with Python and Pygame.  
This project focuses on improving modular design, game state management, and overall file architecture.
The game features increasing difficulty, multiple powerups, and persistent high score tracking using JSON.  

## 📌 Features  

- Player movement with keyboard controls  
- Enemy spawning and increasing difficulty  
- Powerups (slow, shield, double score)  
- Pause system  
- Game over and restart system  
- High score tracking (JSON persistence)  
- Background music and sound effects  

## 📷 Screenshots  

### Menu Screen
<p align="center">
  <img src="screenshots/menu.png" width="500">
</p>  

### Gameplay Screen
<p align="center">
    <img src="screenshots/gameplay.png" width="500">
</p>  

### Highscore Screen
<p align="center">
    <img src="screenshots/highscore.png" width="500">
</p> 

### Information Screen
<p align="center">
    <img src="screenshots/info.png" width="500">  
</p>  

---

## 🛠️ Built With  

- Python 3.12  
- Pygame  

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/JoeBatson/Dodger_Game.git
cd dodger-game
```
### 2. Install dependencies  
```bash
pip install -r requirements.txt
```
### 3. Run the game
```bash
python src/main.py
```

## 🎮 Controls  

| Key | Action |  
|-----|--------|  
| ← / → | Move player |  
| P | Pause / Resume |  
| R | Restart (Game Over) |  
| M | Return to Menu |  
| I | Information |  
  

## 📂 Project Structure  
```
Dodger_Game/
│
├── src/
│   ├── main.py
│   ├── game.py
│   ├── scenes/
│   ├── entities/
│   ├── assets.py
│   ├── config.py
│   ├── highscores.json 
│   ├── requirements.txt 
│   └── utils.py
│
├── assets/
├── screenshots/
├── requirements.txt
├── credits.md
└── README.md
```

## 🙌 Credits  

See [Credits](credits.md) for full attributions.