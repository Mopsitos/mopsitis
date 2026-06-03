import random
import pygame
pygame.init()
rb = pygame.image.load("cartinki/karta.jpg")
class Crosshair():
    def __init__(self):
        self.sprite = pygame.image.load('cartinki/pricel.png')
        self.sprite = pygame.transform.scale(self.sprite, (64, 64))
        self.hitbox = self.sprite.get_rect()
    def draw(self):
        display.blit(self.sprite,self.hitbox)
    def move(self):
        self.hitbox.center = pygame.mouse.get_pos()

class Target():
    def __init__(self):
        self.sprite = pygame.image.load('cartinki/kotik.png')
        self.sprite = pygame.transform.scale(self.sprite, (128, 128))
        self.hitbox = self.sprite.get_rect()
        self.score = 0
        self.sound = pygame.mixer.Sound('cartinki/ay-i-got-sniped-in-flight.wav')
        self.sound.set_volume(0.05)
    def draw(self):
        display.blit(self.sprite,self.hitbox)
    def move(self):
        if self.is_clicked_by(crosschairr):
            self.sound.play()
            w = self.hitbox.width
            h = self.hitbox.height
            self.hitbox.x = random.randint(0,W-w)
            self.hitbox.y = random.randint(0,H-h)
            self.score += 1

    def is_clicked_by(self, crosshair: Crosshair):
        if where_mouse_key(0):
            horiz = self.hitbox.left < crosshair.hitbox.centerx < self.hitbox.right
            vert = self.hitbox.top < crosshair.hitbox.centery < self.hitbox.bottom
            return horiz and vert


crosschairr = Crosshair()
targiiit = Target()

W, H = 800, 600
display = pygame.display.set_mode((W, H))
def is_key_pressed(key): # Вернет True если нажата клавиша key
    return pygame.key.get_pressed()[key]

def where_mouse_key(mouse_key): # Вернет координаты мыши (x,y) если нажата клавиша mouse_key
    if pygame.mouse.get_pressed(num_buttons=5)[mouse_key]:
        return pygame.mouse.get_pos()
# def draw_score(score):
#     font = pygame.font.Font("cartinki/2.ttf", 48)
#     render = font.render(str(score), 1, 'blue')
#     render_hitbox = render.get_rect(topleft=(W/2-37, 50))
#     display.blit(render, render_hitbox)


def draw_score(score):
    font_path = pygame.font.Font("cartinki/2.ttf")
    font = pygame.font.Font("cartinki/2.ttf", 48)

    text_str = str(score)
    main_color = (255, 0, 0)
    outline_color = (0, 0, 0)

    render = font.render(text_str, True, main_color)
    outline_render = font.render(text_str, True, outline_color)

    x, y = W/2-37, 50
    thickness = 4

    display.blit(outline_render, (x - thickness, y - thickness))
    display.blit(outline_render, (x + thickness, y - thickness))
    display.blit(outline_render, (x - thickness, y + thickness))
    display.blit(outline_render, (x + thickness, y + thickness))
    display.blit(outline_render, (x - thickness, y))
    display.blit(outline_render, (x + thickness, y))
    display.blit(outline_render, (x, y - thickness))
    display.blit(outline_render, (x, y + thickness))

    display.blit(render, (x, y))

def main():
    while True:
        # 1) Считывание ввода
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                return


        # -----------------
        # 2) Обновление состояния игры
        crosschairr.move()
        targiiit.move()
        # -----------------
        # 3) Отрисовка обновленного состояния
        display.blit(rb,(0,0))
        targiiit.draw()
        crosschairr.draw()
        draw_score(targiiit.score)
        pygame.display.update()
        pygame.time.delay(1000 // 60)

        # Здесь мы ограничим частоту кадров

 # -----------------
main() # обрати внимание на отсутствие отступа
