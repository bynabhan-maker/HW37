import pygame
pygame.init()

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("My first game screen")
WHITE = (255, 255, 255)
BLUE = (0, 128, 255)
BLACK = (0, 0, 0)

rect_x = 320 - 50
rect_y = 240 - 30
center_rect = pygame.Rect(rect_x, rect_y, 100, 60)
font = pygame.font.SysFont(None, 36)
text_surface = font.render("I'm a rectangle!", True, BLACK)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, center_rect)
    screen.blit(text_surface, (240, 150))
    pygame.display.flip()
pygame.quit()