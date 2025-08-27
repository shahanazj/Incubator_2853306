import pygame
import cv2
import mediapipe as mp
from mosquito import Mosquito
from bee import Bee
from hand import Hand
from settings import *

pygame.init()
pygame.mixer.init()

# Screen setup
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Mosquito Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 50)

# Background
background_img = pygame.image.load("Assets/background.jpg")
background_img = pygame.transform.scale(background_img, (SCREEN_WIDTH, SCREEN_HEIGHT))

# Sound
mosquito_hit_sound = pygame.mixer.Sound(MOSQUITO_HIT_SOUND)

# Mediapipe
mp_hands = mp.solutions.hands
hands_detector = mp_hands.Hands(model_complexity=0,
                                max_num_hands=1,
                                min_detection_confidence=0.5,
                                min_tracking_confidence=0.5)
cap = cv2.VideoCapture(0)

# Buttons
def draw_button(screen, text, x, y, w, h, color, text_color):
    pygame.draw.rect(screen, color, (x, y, w, h))
    txt = font.render(text, True, text_color)
    screen.blit(txt, (x + (w - txt.get_width())//2, y + (h - txt.get_height())//2))

def wait_for_button():
    while True:
        SCREEN.fill((0,150,200))
        draw_button(SCREEN, "START", 500, 250, 280, 80, (0,200,0), (255,255,255))
        draw_button(SCREEN, "EXIT", 500, 400, 280, 80, (200,0,0), (255,255,255))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                cap.release()
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx,my = pygame.mouse.get_pos()
                if 500<=mx<=780 and 250<=my<=330:
                    return True
                elif 500<=mx<=780 and 400<=my<=480:
                    cap.release()
                    pygame.quit()
                    exit()

# Wait for start
wait_for_button()

# Game objects
mosquitoes = [Mosquito() for _ in range(MOSQUITO_COUNT)]
bees = [Bee() for _ in range(BEE_COUNT)]
hand = Hand()
score = 0
game_over = False

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            cap.release()
            pygame.quit()
            exit()

    # ---- Draw background ----
    SCREEN.blit(background_img, (0,0))

    # ---- Mediapipe hand detection ----
    success, frame = cap.read()
    if success:
        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands_detector.process(rgb)
        h, w, _ = frame.shape

        if results.multi_hand_landmarks:
            lm = results.multi_hand_landmarks[0]

            # Hand position (index finger tip)
            x = int(lm.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP].x * SCREEN_WIDTH)
            y = int(lm.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP].y * SCREEN_HEIGHT)

            # Middle finger closed detection
            tip_y = lm.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP].y * h
            mcp_y = lm.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_MCP].y * h
            closed = tip_y > mcp_y

            hand.update(x, y, closed)

    # ---- Game logic ----
    if not game_over:
        for m in mosquitoes:
            m.move()
            m.draw(SCREEN)
            if m.alive and hand.is_closed and hand.rect.colliderect(m.rect):
                m.alive = False
                score += 1
                mosquito_hit_sound.play()

        for b in bees:
            b.move()
            b.draw(SCREEN)
            if hand.is_closed and hand.rect.colliderect(b.rect):
                game_over = True

    # ---- Draw hand ----
    hand.draw(SCREEN)
    hand.draw_hitbox(SCREEN)

    # ---- Score ----
    score_text = font.render(f"Score: {score}", True, (255,255,255))
    SCREEN.blit(score_text, (10,10))

    # ---- Game over ----
    if game_over:
        draw_button(SCREEN, "EXIT", 500,400,280,80,(200,0,0),(255,255,255))
        go_text = font.render("GAME OVER", True, (255,0,0))
        SCREEN.blit(go_text, (SCREEN_WIDTH//2-150, SCREEN_HEIGHT//2-50))
        if pygame.mouse.get_pressed()[0]:
            mx,my = pygame.mouse.get_pos()
            if 500<=mx<=780 and 400<=my<=480:
                cap.release()
                pygame.quit()
                exit()

    pygame.display.update()
    clock.tick(FPS)
