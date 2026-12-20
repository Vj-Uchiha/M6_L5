import math
import pygame
import random

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PLAYER_START_X = 50
PLAYER_START_Y = 500
BULLET_SPEED_Y = 50
ASTEROID_SPEED_X = 40
ASTEROID_SPEED_Y = 30
ASTEROID_START_Y_MIN = 50
ASTEROID_START_Y_MAX = 100
COLLISION_DISTANCE = 27

pygame.init()

icon = pygame.image.load('Images/Icon.png')
pygame.display.set_icon(icon)

Player_image = pygame.image.load('Images/UFO.png')
bg_image = pygame.image.load('Images/Background.png')
bullet_image = pygame.image.load('Images/bullet.png')
asteroid_image = pygame.image.load('Images/Asteroid.png')

display = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
display_caption = pygame.display.set_caption("Space Shooter")

PlayerIMG = pygame.transform.scale(Player_image, (100, 100))
PlayerX = PLAYER_START_X
PlayerY = PLAYER_START_Y
PlayerX_change = 0  
PlayerY_change = 0

#How to set the image as background
bgIMG = pygame.transform.scale(bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
bulletIMG = pygame.transform.scale(bullet_image, (50, 50))
asteroidIMG = pygame.transform.scale(asteroid_image, (50, 50))

asteroidIMG2 = []
asteroidX = []
asteroidY = []  
asteroid_x_change = []
asteroid_y_change = []
number_of_asteroids = 6

for i in range(number_of_asteroids):
    asteroidIMG2.append(pygame.transform.scale(asteroid_image, (50, 50)))
    asteroidX.append(random.randint(0, SCREEN_WIDTH - 50))
    asteroidY.append(random.randint(ASTEROID_START_Y_MIN, ASTEROID_START_Y_MAX))
    asteroid_x_change.append(ASTEROID_SPEED_X)
    asteroid_y_change.append(ASTEROID_SPEED_Y)

bulletX = 0
bulletY = PLAYER_START_Y
bullet_state = "ready"  # "ready" means the bullet is ready to be fired
bulletX_change = 0
bulletY_change = BULLET_SPEED_Y

score_value = 0
score_font = pygame.font.Font('freesansbold.ttf', 32)
TEXTx = 10
TEXTy = 10

over_font = pygame.font.Font('freesansbold.ttf', 64)

def show_score(x, y):
    score = score_font.render("Score : " + str(score_value), True, (255, 0, 0))
    display.blit(score, (x, y))

def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 0, 0))
    display.blit(over_text, (200, 250))

def you_win_text():
    win_text = over_font.render("YOU WIN!", True, (0, 255, 0))
    display.blit(win_text, (200, 250))

def player(x, y):
    display.blit(PlayerIMG, (x, y))

def enemy(x, y, i):
    display.blit(asteroidIMG2[i], (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    display.blit(bulletIMG, (x + 25, y + 10)) 

def is_collision(asteroidX, asteroidY, bulletX, bulletY):
    distance = math.sqrt((math.pow(asteroidX - bulletX, 2)) + (math.pow(asteroidY - bulletY, 2)))
    return distance < COLLISION_DISTANCE

#Game loop
running = True
while running:
    display.blit(bgIMG, (0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                PlayerX_change = -5
            if event.key == pygame.K_RIGHT:
                PlayerX_change = 5
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bulletX = PlayerX
                    bulletY = PlayerY
                    fire_bullet(bulletX, bulletY)

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                PlayerX_change = 0

#PLayer movement
    PlayerX += PlayerX_change 
    PlayerY += PlayerY_change
    PlayerX = max(0, min(PlayerX, SCREEN_WIDTH - 50))
    PlayerY = max(0, min(PlayerY, SCREEN_HEIGHT - 50))

#Enemy movement
    for i in range(number_of_asteroids -1, -1, -1):
        if asteroidY[i] > 340:
          for j in range(number_of_asteroids):
              asteroidY[j] = 2000

              game_over_text()
              break

        asteroidX[i] += asteroid_x_change[i]
        if asteroidX[i] <= 0 or asteroidX[i] >= SCREEN_WIDTH - 50:
            asteroid_x_change[i] *= -1
            asteroidY[i] += asteroid_y_change[i]

        #Collision detection
        collision = is_collision(asteroidX[i], asteroidY[i], bulletX, bulletY)
        if collision:
            bulletY = PlayerY
            bullet_state = "ready"
            score_value += 1
            asteroidIMG2.pop(i)
            asteroidX.pop(i)
            asteroidY.pop(i)
            asteroid_x_change.pop(i)
            asteroid_y_change.pop(i)
            number_of_asteroids -= 1

        else:
            enemy(asteroidX[i], asteroidY[i], i)

    if number_of_asteroids == 0:
        you_win_text()

    if bulletY <= 0:
        bulletY = PlayerY
        bullet_state = "ready"
    
    elif bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change
    
    player(PlayerX, PlayerY)
    show_score(TEXTx, TEXTy)
    
    pygame.display.update()