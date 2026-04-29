# Pong

A modern implementation of the classic arcade game Pong, built with Pygame. Test your reflexes against an AI opponent in this timeless table tennis simulation!

[](https://github.com/user-attachments/assets/d0f9aa2c-a9e9-4380-8cf7-89f1f1bba5de)

## Quick Start

1. Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```
2. Run the game:
    ```bash
    python src/main.py
    ```

## Features

- **Classic Gameplay:** Relive the arcade classic with smooth ball and paddle physics.
- **AI Opponent:** Play against a built-in AI opponent that tracks the ball.
- **Score Tracking:** Automatic scoring system that saves your highest scores between sessions.
- **Clean Visuals:** Simple and clean aesthetic with subtle shadow effects.

## How to Play

### Controls

| Action    | Key          |
| --------- | ------------ |
| Move Up   | `UP ARROW`   |
| Move Down | `DOWN ARROW` |

### Objective

- **Defend:** Use your paddle to hit the ball back to the opponent's side.
- **Score:** Score a point when the opponent misses the ball and it passes their paddle.
- **Win:** Outscore the AI opponent!

## Requirements

- Python 3.x
- `pygame-ce==2.5.6`
- `PyTMX==3.32`
