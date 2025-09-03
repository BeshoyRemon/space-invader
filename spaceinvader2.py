import math
import random
import pygame

# ---------------- Constants ----------------
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 380
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 40
BULLET_SPEED_Y = 10
COLLISION_DISTANCE = 27

# ---------------- Initialize Pygame ----------------
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invader")
icon = pygame.image.load("python.webp")  # Your icon image
pygame.display.set_icon(icon)

# ---------------- Background ----------------
background = pygame.image.load("python.webp")
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

# ---------------- Player ----------------
playerImg = pygame.image.load("cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDIzLTEwL3Jhd3BpeGVsX29mZmljZV8zM19sYXVuY2hfdmVoaWNsZV9faXNvbGF0ZWRfb25fd2hpdGVfYmFja2dyb3VuZF9iMjg4ZDU1NC1iMGQ4LTQ5NzEtYmQ3Zi05YWQ2OWFhNjAyODZfMS5wb.webp")
playerImg = pygame.transform.scale(playerImg, (20, 20))
playerX = PLAYER_START_X
playerY = PLAYER_START_Y
playerX_change = 0

# ---------------- Enemies ----------------
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 10  # Reduced for performance

for i in range(num_of_enemies):
    img = pygame.image.load("R-removebg-preview.png")
    img = pygame.transform.scale(img, (20, 20))
    enemyImg.append(img)
    enemyX.append(random.randint(0, SCREEN_WIDTH - 40))
    enemyY.append(random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX))
    enemyX_change.append(ENEMY_SPEED_X)
    enemyY_change.append(ENEMY_SPEED_Y)

# ---------------- Bullet ----------------
bulletImg = pygame.image.load("bullet.png")
bulletImg = pygame.transform.scale(bulletImg, (16, 32))
bulletX = 0
bulletY = PLAYER_START_Y
bulletY_change = BULLET_SPEED_Y
bullet_state = "ready"  # "ready" or "fire"

# ---------------- Score ----------------
score_value = 0
font = pygame.font.Font("freesansbold.ttf", 32)
textX = 10
textY = 10

# ---------------- Game Over Text ----------------
over_font = pygame.font.Font("freesansbold.ttf", 64)

# ---------------- Functions ----------------
def show_score(x, y):
    score = font.render("Score: " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_over_text():
    over_text = over_font.render("GAME OVER!", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))

def player(x, y):
    screen.blit(playerImg, (x, y))

def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))

def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.hypot(enemyX - bulletX, enemyY - bulletY)
    return distance < COLLISION_DISTANCE

# ---------------- Game Loop ----------------
running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    # ---------------- Event Handling ----------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Key pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            if event.key == pygame.K_RIGHT:
                playerX_change = 5
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bulletX = playerX
                bulletY = playerY
                fire_bullet(bulletX, bulletY)

        # Key released
        if event.type == pygame.KEYUP:
            if event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                playerX_change = 0

    # ---------------- Player Movement ----------------
    playerX += playerX_change
    playerX = max(0, min(playerX, SCREEN_WIDTH - 48))

    # ---------------- Enemy Movement ----------------
    for i in range(num_of_enemies):
        if enemyY[i] > 340:
            for j in range(num_of_enemies):
                enemyY[j] = 2000  # Move off-screen
            game_over_text()
            running = False
            break

        enemyX[i] += enemyX_change[i]
        if enemyX[i] <= 0 or enemyX[i] >= SCREEN_WIDTH - 40:
            enemyX_change[i] *= -1
            enemyY[i] += enemyY_change[i]

        # Collision detection
        if isCollision(enemyX[i], enemyY[i], bulletX, bulletY):
            bulletY = playerY
            bullet_state = "ready"
            score_value += 1
            enemyX[i] = random.randint(0, SCREEN_WIDTH - 40)
            enemyY[i] = random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX)

        enemy(enemyX[i], enemyY[i], i)

    # ---------------- Bullet Movement ----------------
    if bulletY <= 0:
        bulletY = PLAYER_START_Y
        bullet_state = "ready"

    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    # ---------------- Draw Player and Score ----------------
    player(playerX, playerY)
    show_score(textX, textY)
    pygame.display.update()