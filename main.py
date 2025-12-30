import cv2
import mediapipe as mp
import pygame
import random
import sys
import time
last_change = time.time()

# -------------------- GAME STATES --------------------
START = "START"
PLAYING = "PLAYING"
PAUSED = "PAUSED"
GAME_OVER = "GAME_OVER"

game_state = START

# -------------------- PYGAME SETUP --------------------
pygame.init()
WIDTH, HEIGHT = 600, 600
BLOCK = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hand Gesture Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

# -------------------- MEDIAPIPE SETUP --------------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# -------------------- GAME VARIABLES --------------------
def reset_game():
    global snake, direction, food, score
    snake = [(100, 100), (80, 100), (60, 100)]
    direction = "RIGHT"
    food = (
        random.randrange(0, WIDTH, BLOCK),
        random.randrange(0, HEIGHT, BLOCK)
    )
    score = 0

reset_game()

# -------------------- BUTTON FUNCTION --------------------
def draw_button(text, x, y, w, h):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()

    rect = pygame.Rect(x, y, w, h)
    pygame.draw.rect(screen, (0, 255, 0), rect)

    label = font.render(text, True, (0, 0, 0))
    screen.blit(label, (x + 15, y + 10))

    if rect.collidepoint(mouse):
        if click[0]:
            return True
    return False

# -------------------- HAND GESTURE --------------------
def get_direction_from_hand():
    global direction, last_change

    ret, frame = cap.read()
    if not ret:
        return

    # frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            index_tip = hand.landmark[8]
            x, y = index_tip.x, index_tip.y

            CENTER_MIN = 0.4
            CENTER_MAX = 0.6

            new_direction = direction

            if y < CENTER_MIN:
                new_direction = "UP"
            elif y > CENTER_MAX:
                new_direction = "DOWN"
            elif x < CENTER_MIN:
                new_direction = "RIGHT"   # mirror corrected
            elif x > CENTER_MAX:
                new_direction = "LEFT"

            opposites = {
                "UP": "DOWN",
                "DOWN": "UP",
                "LEFT": "RIGHT",
                "RIGHT": "LEFT"
            }

            #  THIS IS WHERE time logic goes
            if (
                new_direction != direction and
                new_direction != opposites.get(direction) and
                time.time() - last_change > 0.15   # 150 ms delay
            ):
                direction = new_direction
                last_change = time.time()

            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Hand Controller", frame)
    if cv2.waitKey(1) == 27:
        pygame.quit()
        cap.release()
        cv2.destroyAllWindows()
        sys.exit()


# -------------------- GAME LOOP --------------------
running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                if game_state == PLAYING:
                    game_state = PAUSED
                elif game_state == PAUSED:
                    game_state = PLAYING

    screen.fill((0, 0, 0))

    # ---------- START SCREEN ----------
    if game_state == START:
        title = font.render("Hand Gesture Snake Game", True, (255, 255, 255))
        screen.blit(title, (140, 220))

        if draw_button("START", 250, 300, 100, 50):
            reset_game()
            game_state = PLAYING

        pygame.display.update()
        continue

    # ---------- PAUSED ----------
    if game_state == PAUSED:
        pause_text = font.render("PAUSED (Press P)", True, (255, 255, 255))
        screen.blit(pause_text, (180, 280))
        pygame.display.update()
        continue

    # ---------- GAME OVER ----------
    if game_state == GAME_OVER:
        over = font.render("GAME OVER", True, (255, 0, 0))
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))

        screen.blit(over, (220, 230))
        screen.blit(score_text, (240, 270))

        if draw_button("PLAY AGAIN", 220, 330, 160, 50):
            reset_game()
            game_state = PLAYING

        pygame.display.update()
        continue

    # ---------- PLAYING ----------
    if game_state == PLAYING:
        get_direction_from_hand()

        x, y = snake[0]
        if direction == "UP":
            y -= BLOCK
        elif direction == "DOWN":
            y += BLOCK
        elif direction == "LEFT":
            x -= BLOCK
        elif direction == "RIGHT":
            x += BLOCK

        new_head = (x, y)
        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            food = (
                random.randrange(0, WIDTH, BLOCK),
                random.randrange(0, HEIGHT, BLOCK)
            )
        else:
            snake.pop()

        # Collision
        if (
            x < 0 or x >= WIDTH or
            y < 0 or y >= HEIGHT or
            new_head in snake[1:]
        ):
            game_state = GAME_OVER

        for block in snake:
            pygame.draw.rect(screen, (0, 255, 0), (*block, BLOCK, BLOCK))
        pygame.draw.rect(screen, (255, 0, 0), (*food, BLOCK, BLOCK))

        score_display = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_display, (10, 10))

        pygame.display.update()
        clock.tick(10)

# -------------------- CLEAN EXIT --------------------
pygame.quit()
cap.release()
cv2.destroyAllWindows()
