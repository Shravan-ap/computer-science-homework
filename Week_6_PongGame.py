import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Pong")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 50)


p1 = pygame.Rect(30, 200, 15, 100)
p2 = pygame.Rect(755, 200, 15, 100)
ball = pygame.Rect(390, 240, 20, 20)

bx, by = 5, 4
score1 = score2 = 0

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    
    if keys[pygame.K_w]:
        p1.y -= 6
    if keys[pygame.K_s]:
        p1.y += 6
    if keys[pygame.K_UP]:
        p2.y -= 6
    if keys[pygame.K_DOWN]:
        p2.y += 6

    p1.clamp_ip(screen.get_rect())
    p2.clamp_ip(screen.get_rect())


    ball.x += bx
    ball.y += by


    if ball.top <= 0 or ball.bottom >= 500:
        by *= -1


    if ball.colliderect(p1) and bx < 0:
        bx *= -1
    if ball.colliderect(p2) and bx > 0:
        bx *= -1


    if ball.left <= 0:
        score2 += 1
        ball.center = (400, 250)
        bx = 5

    if ball.right >= 800:
        score1 += 1
        ball.center = (400, 250)
        bx = -5


    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 255, 255), p1)
    pygame.draw.rect(screen, (255, 255, 255), p2)
    pygame.draw.ellipse(screen, (255, 255, 255), ball)
    pygame.draw.line(screen, (255, 255, 255), (400, 0), (400, 500))

    screen.blit(font.render(str(score1), True, (255, 255, 255)), (300, 20))
    screen.blit(font.render(str(score2), True, (255, 255, 255)), (480, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
