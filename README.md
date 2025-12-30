🐍 Hand Gesture Controlled Snake Game
📌 About the Project

This project is a Snake Game controlled using hand gestures instead of a keyboard.
A webcam detects the player’s hand, and the movement of the index finger controls the snake direction.

🛠 Technologies Used

Python

OpenCV

MediaPipe

Pygame

⚙ How It Works

Camera captures live video

MediaPipe tracks the index finger

Finger direction decides snake movement

Snake moves in real time in the game window

📁 Project Structure
main.py          → Runs the game  
hand_tracking.py → Detects hand & direction  
snake_game.py    → Snake game logic  
requirements.txt → Required libraries  

▶ How to Run

pip install -r requirements.txt

python main.py

🎮 How to Play

Show your index finger to the camera and move it to control the snake.
Eat food to increase score and avoid collisions.

✅ Conclusion

This project demonstrates the use of computer vision and hand gesture recognition as an alternative input method.


