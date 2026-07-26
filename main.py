import pygame
import sys

# Initialize Pygame
pygame.init()

# Window size
WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Set window caption
pygame.display.set_caption("My first game screen")

# Background colour (Grey)
GREY = (58, 58, 58)

# Load the image
# Replace "image.png" with your image file name
image = pygame.image.load("image.png")

# Resize image to (300, 300)
image = pygame.transform.scale(image, (300, 300))

# Get image rectangle and place it at the center
image_rect = image.get_rect(center=(WIDTH // 2, HEIGHT // 2))

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the background
    screen.fill(GREY)

    # Draw the image at the center
    screen.blit(image, image_rect)

    # Update the display
    pygame.display.flip()

# Quit Pygame
pygame.quit()
sys.exit()