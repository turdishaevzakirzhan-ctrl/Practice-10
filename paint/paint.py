import pygame

pygame.init()


WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint App")

clock = pygame.time.Clock()


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE  = (0, 0, 255)
GRAY  = (200, 200, 200)

color = BLACK  


mode = "draw"  


drawing = False
start_pos = None


font = pygame.font.SysFont(None, 22)


screen.fill(WHITE)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                mode = "draw"
            elif event.key == pygame.K_r:
                mode = "rect"
            elif event.key == pygame.K_c:
                mode = "circle"
            elif event.key == pygame.K_e:
                mode = "erase"


            elif event.key == pygame.K_1:
                color = RED
            elif event.key == pygame.K_2:
                color = GREEN
            elif event.key == pygame.K_3:
                color = BLUE
            elif event.key == pygame.K_4:
                color = BLACK


        if event.type == pygame.MOUSEBUTTONDOWN:
            drawing = True
            start_pos = event.pos


        if event.type == pygame.MOUSEBUTTONUP:
            drawing = False


            if mode == "rect":
                end_pos = event.pos
                rect = pygame.Rect(start_pos,
                                   (end_pos[0] - start_pos[0],
                                    end_pos[1] - start_pos[1]))
                pygame.draw.rect(screen, color, rect, 2)


            elif mode == "circle":
                end_pos = event.pos
                radius = int(((end_pos[0] - start_pos[0])**2 +
                              (end_pos[1] - start_pos[1])**2) ** 0.5)
                pygame.draw.circle(screen, color, start_pos, radius, 2)


        if event.type == pygame.MOUSEMOTION and drawing:
            x, y = event.pos


            if mode == "draw":
                pygame.draw.circle(screen, color, (x, y), 3)

  
            elif mode == "erase":
                pygame.draw.circle(screen, WHITE, (x, y), 10)


    pygame.draw.rect(screen, GRAY, (5, 5, 300, 140))

    instructions = [
        "D - Draw",
        "R - Rectangle",
        "C - Circle",
        "E - Eraser",
        "1 - Red | 2 - Green | 3 - Blue | 4 - Black",
        f"Mode: {mode}"
    ]

    y_offset = 10
    for line in instructions:
        text = font.render(line, True, BLACK)
        screen.blit(text, (10, y_offset))
        y_offset += 20

    pygame.display.update()
    clock.tick(60)

pygame.quit()