import pygame
import sys
import labor

pygame.init()

# Window settings
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mäng")

clock = pygame.time.Clock()

# Colors
BACKGROUND = (20, 22, 35)
WHITE = (255, 255, 255)
BUTTON_COLOR = (45, 50, 75)
BUTTON_HOVER = (75, 90, 140)

# Fonts
title_font = pygame.font.SysFont("arial", 64, bold=True)
button_font = pygame.font.SysFont("arial", 30)

# Title
title = title_font.render("Mäng", True, WHITE)

# Buttons
buttons = [
    {"text": "Alsuta!", "y": 260},
    {"text": "Sätted", "y": 340},
    {"text": "Tegijad", "y": 420}
]

for button in buttons:
    button["rect"] = pygame.Rect(300, button["y"], 300, 60)

# Main loop
running = True

while running:
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                for button in buttons:
                    if button["rect"].collidepoint(mouse_pos):
                        print(button["text"], "clicked!")
                        if button["text"] == "Alsuta!":
                            labor.kaivita_labor(screen, clock)

    # Background
    screen.fill(BACKGROUND)

    # Draw title
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 100))

    # Draw buttons
    for button in buttons:
        color = BUTTON_HOVER if button["rect"].collidepoint(mouse_pos) else BUTTON_COLOR

        pygame.draw.rect(screen, color, button["rect"], border_radius=12)

        text = button_font.render(button["text"], True, WHITE)

        screen.blit(
            text,
            (
                button["rect"].centerx - text.get_width() // 2,
                button["rect"].centery - text.get_height() // 2
            )
        )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()