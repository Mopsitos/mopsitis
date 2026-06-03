import pygame
pygame.init()
window_size = (400, 400)
screen = pygame.display.set_mode(window_size)
pygame.display.set_caption("Peter the Piglet")
# Загружаем изображение
background_image = pygame.image.load("kotik.png")

# Подгоняем масштаб под размер окна
background_image = pygame.transform.scale(background_image, window_size)

# Накладываем изображение на поверхность
screen.blit(background_image, (0, 0))
pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()