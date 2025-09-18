import random
from time import sleep

import pygame

#===================================
# CONSTANT

SCREEN_WIDTH, SCREEN_HEIGHT = 900, 480
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()            #get a pygame clock object
game_over = False

SCORE = 0
SPEED = 5

player = pygame.image.load('player.bmp').convert()
player = pygame.transform.scale(player, (50, 90))

background = pygame.image.load('background.bmp').convert()
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

replay_image = pygame.image.load("replay.bmp").convert()

obstacle_1 = pygame.image.load('obstacle_1.bmp').convert()
obstacle_1 = pygame.transform.scale(obstacle_1, (25, 50))
obstacle_2 = pygame.image.load('obstacle_2.bmp').convert()
obstacle_2 = pygame.transform.scale(obstacle_2, (25, 50))

list_obstacle = [obstacle_1, obstacle_2]

screen.blit(background, (0, 0))
objects = []

pygame.init()
FRONT = pygame.font.Font(None, 36)
#=========================================


class GameObject:
    def __init__(self, image, height, speed):
        self.speed = speed
        self.image = image
        self.pos = image.get_rect().move(SCREEN_WIDTH, height)
    def move(self):
        self.pos = self.pos.move(self.speed, 0)

class Dino:
    ground = 345


    def __init__(self, image):
        self.image = image
        self.pos = image.get_rect()
        self.pos.x = 10
        self.pos.y = Dino.ground
        self.is_jumping = False
        self.jump_velocity = 0

    def jump(self):
        if not self.is_jumping:
            self.is_jumping = True
            self.jump_velocity = -18

    def update(self):
        if self.is_jumping:
            self.pos.y += self.jump_velocity
            self.jump_velocity += 1
            if self.pos.y >= self.ground:
                self.pos.y = self.ground
                self.is_jumping = False
player = Dino(player)

def check_impact(player, objects):
    if len(objects) == 0:
        return False
    if ((objects[0].pos.left <= player.pos.right and player.pos.bottom >= objects[0].pos.top)
            or (len(objects) == 2 and objects[1].pos.left <= player.pos.right and player.pos.bottom >= objects[1].pos.top)):
        return True
    return False

#=====================================
# Body

while True:
    screen.blit(background, (0, 0))
    score_text = FRONT.render(f"{SCORE}", True, (0, 0, 0))
    screen.blit(score_text, (SCREEN_WIDTH-123, 10))


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    if not game_over:
        if len(objects) == 0 or (random.randint(0, 31) == 3 and objects[-1].pos.right < SCREEN_WIDTH - 180):
            # objects.append(GameObject(obstacle_1, 365, -SPEED))
            # objects.append(GameObject(obstacle_2, 36, -SPEED))
            objects.append(GameObject(random.choice(list_obstacle), 375, -SPEED))

        if pygame.key.get_pressed()[pygame.K_SPACE]:
            player.jump()
        player.update()

        for o in objects:
            screen.blit(background, o.pos, o.pos)
        for o in objects:
            o.move()
            if o.pos.right < 0:
                objects.remove(o)
            else:
                screen.blit(o.image, o.pos)
        if check_impact(player, objects):
            game_over = True

        SCORE += SPEED
        screen.blit(player.image, player.pos)

    else:
        over_text = FRONT.render(f"G A M E   O V E R", True, (255, 0, 0))
        screen.blit(over_text, (SCREEN_WIDTH / 2 - 80, SCREEN_HEIGHT / 2 - 50))
        screen.blit(replay_image, (SCREEN_WIDTH / 2 - 2, SCREEN_HEIGHT / 2 - 25))
        if pygame.key.get_pressed()[pygame.K_SPACE]:
            game_over = False
            SCORE = 0
            objects.clear()

    pygame.display.flip()
    clock.tick(60)
    # print(len(objects))

#=========================================