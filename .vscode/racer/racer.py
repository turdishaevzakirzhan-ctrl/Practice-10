import pygame
import random


pygame.init()


WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Game")


player_img = pygame.image.load("player.png")
player_img = pygame.transform.rotate(player_img, 180)
enemy_img = pygame.image.load("enemy.png")
coin_img = pygame.image.load("coin.png")


player_img = pygame.transform.scale(player_img, (80, 120))
enemy_img = pygame.transform.scale(enemy_img, (80, 120))
coin_img = pygame.transform.scale(coin_img, (30, 30))


player_x = WIDTH // 2 - 25
player_y = HEIGHT - 120
player_speed = 5


enemy_x = random.randint(50, WIDTH - 50)
enemy_y = -100
enemy_speed = 5


coins = []


score = 0


font = pygame.font.SysFont(None, 36)


clock = pygame.time.Clock()


SPAWN_COIN = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_COIN, 2000)


running = True
while running:
    screen.fill((30, 30, 30))  

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


        if event.type == SPAWN_COIN:
            coin_x = random.randint(40, WIDTH - 40)
            coin_y = -50
            coins.append([coin_x, coin_y])


    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed


    player_x = max(0, min(WIDTH - 50, player_x))


    enemy_y += enemy_speed


    if enemy_y > HEIGHT:
        enemy_y = -100
        enemy_x = random.randint(50, WIDTH - 50)


    for coin in coins[:]:
        coin[1] += 5  


        screen.blit(coin_img, (coin[0], coin[1]))


        player_rect = pygame.Rect(player_x, player_y, 50, 90)
        coin_rect = pygame.Rect(coin[0], coin[1], 30, 30)

        if player_rect.colliderect(coin_rect):
            coins.remove(coin)
            score += 1


        elif coin[1] > HEIGHT:
            coins.remove(coin)


    enemy_rect = pygame.Rect(enemy_x, enemy_y, 50, 90)
    player_rect = pygame.Rect(player_x, player_y, 50, 90)

    if player_rect.colliderect(enemy_rect):
        print("GAME OVER")
        running = False


    screen.blit(player_img, (player_x, player_y))
    screen.blit(enemy_img, (enemy_x, enemy_y))


    score_text = font.render(f"Coins: {score}", True, (255, 255, 255))
    screen.blit(score_text, (WIDTH - 140, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()