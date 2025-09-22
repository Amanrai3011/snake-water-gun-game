# Snake Water Gun Game 🐍💧🔫

A simple command-line implementation of the classic "Snake Water Gun" game (similar to Rock Paper Scissors) built with Python.

## Game Rules

The game follows these simple rules:
- **Snake** drinks **Water** → Snake wins 🐍 > 💧
- **Gun** shoots **Snake** → Gun wins 🔫 > 🐍  
- **Water** douses **Gun** → Water wins 💧 > 🔫
- Same choices → Draw

## How to Play

1. Run the program
2. Enter your choice when prompted:
   - `s` for Snake
   - `w` for Water
   - `g` for Gun
3. The computer will randomly select its choice
4. The winner will be announced!

## Installation & Usage

### Prerequisites
- Python 3.6 or higher

### Running the Game

1. Clone this repository:
```bash
git clone https://github.com/yourusername/snake-water-gun-game.git
cd snake-water-gun-game
```

2. Run the game:
```bash
python Main.py
```

### Example Gameplay

```
Enter your choice: s
You chose Snake
Computer chose Water
You win!
```

## Code Structure

The game uses a simple numeric system:
- `1` represents Snake
- `-1` represents Water  
- `0` represents Gun

This allows for clean logic implementation and easy extension of the game rules.

## Features

- Random computer choice generation
- Input validation through dictionary mapping
- Clear win/lose/draw logic
- Human-readable output for both player and computer choices

## Future Enhancements

- [ ] Add input validation for invalid entries
- [ ] Implement score tracking across multiple rounds
- [ ] Add a best-of-n rounds feature
- [ ] Create a GUI version
- [ ] Add multiplayer support

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

This project is open source and available under the [MIT License](LICENSE).

---
*Happy Gaming! 🎮*