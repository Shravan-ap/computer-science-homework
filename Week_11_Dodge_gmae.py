import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 500))
pygame.display.set_caption("Dodge the Blocks")
clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 30)

player = pygame.Rect(275, 400, 50, 50)
blocks = []

score = 0
speed = 4
game_over = False
running = True

while running:

    screen.fill((25, 25, 35))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_over:
                player.x, player.y = 275, 400
                blocks.clear()
                score = 0
                speed = 4
                game_over = False

    keys = pygame.key.get_pressed()

    if not game_over:

       
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= 6

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += 6

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= 6

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += 6

       
        player.clamp_ip(screen.get_rect())

        
        if random.randint(1, 25) == 1:
            blocks.append(pygame.Rect(
                random.randint(0, 570), -40, 30, 30
            ))

       
        for block in blocks[:]:
            block.y += speed

            if block.y > 500:
                blocks.remove(block)
                score += 1

            if player.colliderect(block):
                game_over = True

        speed = 4 + score // 5

        pygame.draw.rect(screen, (80, 180, 255), player)

        for block in blocks:
            pygame.draw.rect(screen, (255, 75, 75), block)

        screen.blit(font.render(
            f"Score: {score}", True, (255, 255, 255)
        ), (20, 20))

    else:
        screen.blit(font.render(
            "GAME OVER!", True, (255, 70, 70)
        ), (210, 190))

        screen.blit(font.render(
            "Press SPACE to restart", True, (255, 255, 255)
        ), (145, 250))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
