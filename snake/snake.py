import pygame
import random

pygame.init()


WIDTH, HEIGHT = 600, 400
CELL = 20 

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)


snake = [(100, 100), (80, 100), (60, 100)]  
dx, dy = CELL, 0  

score = 0
level = 1
speed = 10


def generate_food():
    while True:
        x = random.randrange(0, WIDTH, CELL)
        y = random.randrange(0, HEIGHT, CELL)
        if (x, y) not in snake:
            return x, y

food = generate_food()


running = True
while running:
    screen.fill((30, 30, 30))


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and dy == 0:
                dx, dy = 0, -CELL
            elif event.key == pygame.K_DOWN and dy == 0:
                dx, dy = 0, CELL
            elif event.key == pygame.K_LEFT and dx == 0:
                dx, dy = -CELL, 0
            elif event.key == pygame.K_RIGHT and dx == 0:
                dx, dy = CELL, 0


    head_x, head_y = snake[0]
    new_head = (head_x + dx, head_y + dy)


    if (new_head[0] < 0 or new_head[0] >= WIDTH or
        new_head[1] < 0 or new_head[1] >= HEIGHT):
        print("GAME OVER (wall)")
        running = False


    if new_head in snake:
        print("GAME OVER (self)")
        running = False

    snake.insert(0, new_head)


    if new_head == food:
        score += 1


        if score % 4 == 0:
            level += 1
            speed += 2

        food = generate_food()
    else:
        snake.pop()  


    pygame.draw.rect(screen, (255, 0, 0), (*food, CELL, CELL))


    for segment in snake:
        pygame.draw.rect(screen, (0, 255, 0), (*segment, CELL, CELL))


    text = font.render(f"Score: {score}   Level: {level}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.update()
    clock.tick(speed)

pygame.quit()