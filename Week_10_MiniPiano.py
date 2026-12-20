import pygame
import math
from array import array

pygame.mixer.pre_init(44100, -16, 1, 512)
pygame.init()

screen = pygame.display.set_mode((800, 350))
pygame.display.set_caption("Mini Piano")

WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
BLUE = (100, 170, 230)

font = pygame.font.SysFont("Arial", 16)

notes = {
    "A": 261.63, "W": 277.18,
    "S": 293.66, "E": 311.13,
    "D": 329.63, "F": 349.23,
    "T": 369.99, "G": 392.00,
    "Y": 415.30, "H": 440.00,
    "U": 466.16, "J": 493.88,
    "K": 523.25
}

def make_sound(freq):
    samples = array("h")
    for i in range(11025):
        t = i / 44100
        wave = math.sin(2 * math.pi * freq * t)
        samples.append(int(14000 * wave * math.exp(-t * 12)))
    return pygame.mixer.Sound(buffer=samples.tobytes())

sounds = {key: make_sound(freq) for key, freq in notes.items()}

white = ["A", "S", "D", "F", "G", "H", "J", "K"]
black = ["W", "E", "T", "Y", "U"]
positions = [0, 1, 3, 4, 5]

pressed = None
running = True

while running:

    screen.fill((35, 38, 45))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            key = pygame.key.name(event.key).upper()
            if key in sounds:
                sounds[key].play()
                pressed = key

        if event.type == pygame.KEYUP:
            pressed = None

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos

            if y > 80:
                for i, key in enumerate(black):
                    bx = 40 + (positions[i] + 1) * 90 - 27
                    if pygame.Rect(bx, 80, 54, 140).collidepoint(x, y):
                        pressed = key
                        sounds[key].play()
                        break
                else:
                    if 40 <= x < 760:
                        key = white[(x - 40) // 90]
                        pressed = key
                        sounds[key].play()

    
    for i, key in enumerate(white):
        rect = pygame.Rect(40 + i * 90, 80, 90, 230)
        pygame.draw.rect(screen, BLUE if pressed == key else WHITE, rect)
        pygame.draw.rect(screen, BLACK, rect, 2)
        screen.blit(font.render(key, True, BLACK), (rect.centerx - 5, 280))


    for i, key in enumerate(black):
        x = 40 + (positions[i] + 1) * 90 - 27
        rect = pygame.Rect(x, 80, 54, 140)
        pygame.draw.rect(screen, BLUE if pressed == key else BLACK, rect)
        screen.blit(font.render(key, True, WHITE), (rect.centerx - 5, 185))

    screen.blit(font.render("MINI VIRTUAL PIANO", True, WHITE), (40, 25))

    pygame.display.flip()

pygame.quit()
