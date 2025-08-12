# Mastermind Game 

##  Overview
This project was built as part of the LinkedIn REACH Apprenticeship take-home challenge.  
It demonstrates my ability to design and implement a backend-driven Python application with:
- Clean architecture
- OOP principles
- External API integration
- Persistent storage
- Unit testing

---

##  Game Description
The Mastermind Game is a Python-based number guessing game with:

- **Modes:** Single-player and Two-player
- **Difficulty levels:** Easy (4 digits), Medium (5 digits), Hard (6 digits)
- **Secret code generation:** via [Random.org API](https://www.random.org/) with a local random fallback
- **Hint system:** One per game (reveals one random digit)
- **Guess history tracking**
- **Best score saving:** fewest attempts + fastest time, stored in JSON
- **Game timer:** measures total duration for each play
- **Separation of concerns:** core logic isolated from I/O



---
## Technologies Used

- **Python 3.12** – core programming language  
- **Standard libraries:**  
  - `random` – secret code generation  
  - `time` – game timer for total duration tracking  
  - `json` – storing and retrieving best scores  
  - `unittest` – automated unit testing for core logic
- **External libraries:**
  - `requests` - API integration with random.org
- **Testing:**  
  - Python `unittest` framework with mock inputs/outputs  
  - Automated test coverage for main game logic  
- **Design principles:**  
  - Separation of concerns – isolated game logic from I/O  
  - Modular architecture with reusable and independent components  
---
## Thought Process
- **Started with the core game logic** – implemented single-player mode and integrated Random.org API.
- **Applied separation of concerns** – split responsibilities into dedicated modules for API calls, user interaction, game logic, and score management.
- **Added persistent storage** – used JSON to save the best scores for all difficulty levels.
- **Extended functionality** – implemented two-player mode for competitive play.
- **Enhanced user experience** – added a timer to track total duration and performance ranking.
- **Ensured reliability** – wrote unit tests to validate key game mechanics.
---
## Project Structure
```
mastermind_game/
│
├── api.py              # Fetches random secret code from external API (fallback to randint)
├── game.py             # Core game logic (history, hints, input validation, guess evaluation)
├── io_utils.py         # User interaction functions (ask, say)
├── main.py             # Entry point — runs the game loop
├── player.py           # Player class: tracks attempts, hints, and win status
├── score_manager.py    # Stores and retrieves best scores (JSON)
├── utils.py            # Helper functions
├── test_game.py        # Unit tests for core game logic
├── README.md           # Project documentation
```
## Installation and Running
1. Clone the repository:
```bash 
git clone https://github.com/katebabakova444/mastermind_game.git
```
2. Install dependencies:
```bash
pip install requests
```
3. Run the game:
```bash
python main.py
```
4. Run tests with:
```bash
python -m unittest test_game.py
```
## How to play
**Follow the prompts to:**
- Choose Single-player or Two-player mode
- Enter your name(s)
- Select a difficulty level(Easy, Medium, Hard)
- Guess the secret code (digits 0-7)
- Or type hint to reveal one random digit(1 per game)
- Or type history to see all previous guesses and results
## Example Output
```bash 
Select Game Mode:
1. Single player
2. Two players
Enter 1 or 2: 1
Enter your name: Kate
Choose difficulty level (Easy, Medium, Hard): easy
Game started!
Enter your guess(4 digits from 0 to 7) or type 'hint' / 'history': 1234
Attempt 1: [1, 2, 3, 4] - 0 black peg(s), 1 white peg(s)
You have 9 attempts left.
Enter your guess(4 digits from 0 to 7) or type 'hint' / 'history': 0375
Attempt 2: [0, 3, 7, 5] - 4 black peg(s), 0 white peg(s)
Congratulations! You won in 2 attempt(s).
```
## Author
Kateryna Babakova