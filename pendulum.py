import pygame
import math
import sys
import time

pygame.init()

WIDTH, HEIGHT = 500, 400
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pendulum Simulator")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
ANCHOR_COLOR = (0, 255, 0)
BALL_COLOR = (0, 0, 255)

clock = pygame.time.Clock()

start_angle = 0
angle = 90
rope_length = 150
anchor_x = WIDTH // 2
anchor_y = HEIGHT // 2

def deg_to_rad(deg):
    return deg * math.pi / 180

start_time = time.time()

run = True
while run:
    clock.tick(60)
    WIN.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    t = time.time() - start_time
    angle = start_angle + 90 * math.sin(t)

    rad = deg_to_rad(angle)

    ball_x = rope_length * math.sin(rad) + anchor_x
    ball_y = rope_length * math.cos(rad) + anchor_y

    pygame.draw.line(WIN, BLACK, (anchor_x, anchor_y), (ball_x, ball_y), 2)

    pygame.draw.circle(WIN, ANCHOR_COLOR, (anchor_x, anchor_y), 15)

    pygame.draw.circle(WIN, BALL_COLOR, (int(ball_x), int(ball_y)), 20)

    pygame.display.update()

pygame.quit()
sys.exit()