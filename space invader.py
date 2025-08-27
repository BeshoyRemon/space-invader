import math
import random
import pygame

SCREEN_WIDTH=1500
SCREEN_HEIGHT=1500
PLAYER_START_X=355
PLAYER_START_Y=380
ENEMY_START_Y_MIN=50
ENEMY_START_Y_MAX=150
ENEMY_SPEED_X=5
ENEMY_SPEED_Y=5
BULLET_SPEED_Y=20
COLLISSION_DISTANCE=25

pygame.init()
screen=pygame.display.set_mode(SCREEN_WIDTH,SCREEN_HEIGHT)
pygame.display.set_caption("Space Invader")
icon=pygame.image.load("python.webp")
pygame.display.set_icon(icon)

playerImg=pygame.image.load("cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDIzLTEwL3Jhd3BpeGVsX29mZmljZV8zM19sYXVuY2hfdmVoaWNsZV9faXNvbGF0ZWRfb25fd2hpdGVfYmFja2dyb3VuZF9iMjg4ZDU1NC1iMGQ4LTQ5NzEtYmQ3Zi05YWQ2OWFhNjAyODZfMS5wb-removebg-previ.png")
playerX=PLAYER_START_X
playerY=PLAYER_START_Y
playerX_change=0

enemyImg=[]
enemyX=[]
enemyY=[]
enemyX_change=[]
enemyY_change=[]
num_of_enemies=100
for _i in range(num_of_enemies):
    enemyImg.append(pygame.image.load("R-removebg-preview.png"))
    enemyX.append(random.randint(0, SCREEN_WIDTH-64))
    enemyY.append(random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX))
    enemyX_change.append(ENEMY_SPEED_X)
    enemyY_change.append(ENEMY_SPEED_Y)

bulletImg=pygame.image.load("bullet for space invader game.png")