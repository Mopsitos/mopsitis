import pygame as pg
import random
import time
import pygame_menu

pg.init()
W, H = 480, 640
display = pg.display.set_mode((W, H))
GRAVITY = 1
JUMP = -30
PLATFORM_WIDTH = 105
MIN_GAP = 90
MAX_GAP = 180
derevnaaa = pg.image.load("cartinki/resize/solnishko.jpg")
derevnaaa = pg.transform.scale(derevnaaa,size=[W,H ])
score = 0
my_font = "cartinki/1.ttf"
font = pg.font.Font(my_font,36)
color = 0,0,0
def draw_score():
    # 1. Подготовка текста
    score_text = font.render(f"Score: {int(score)}", True, color)
    text_rect = score_text.get_rect(topleft=(15, 15))

    # 2. Создание фонового прямоугольника с небольшим отступом (padding)
    # inflate расширяет rect на указанное количество пикселей
    bg_rect = text_rect.inflate(20, 10)

    # 3. Отрисовка подложки (черный цвет, можно добавить альфа-канал)
    pg.draw.rect(display, (232, 202, 209), bg_rect)

    # 4. Отрисовка рамки (опционально, для четкости)
    pg.draw.rect(display, (237, 33, 81), bg_rect, 2)

    # 5. Вывод текста поверх подложки
    display.blit(score_text, text_rect)

class Sprite(pg.sprite.Sprite):
    def __init__(self, x, y, image_path):
        super().__init__()
        self.image = pg.image.load(image_path)
        self.rect = self.image.get_rect(center=(x, y))
        self.dead = False

    def update(self):
        super().update()

    def draw(self):
        display.blit(self.image, self.rect)

    def kill(self):
        self.dead = True
        super().kill()


class Player(Sprite):
    def __init__(self):
        super().__init__(W // 2, H // 2, 'cartinki/resize/maxxwel2.png' )
        self.image_left = self.image
        self.image_right = pg.transform.flip(self.image, True, False)
        self.speed = 0


    def update(self):
        if self.dead:
            return
        keys = pg.key.get_pressed()
        if keys[pg.K_LEFT] or keys[pg.K_a]:
            self.rect.x -= 5

            self.image = self.image_right
        if keys[pg.K_RIGHT] or keys[pg.K_d]:
            self.rect.x += 5
            self.image = self.image_left
        if self.rect.left > W:
            self.rect.left = 0
        if self.rect.right < 0:
                self.rect.right = W
        if self.rect.y > H:
            self.kill()

        self.speed += GRAVITY
        self.rect.y += self.speed

    def draw(self):
        if self.dead:  # if self.rect.y > H:
            show_end_screen()
        # self.rect.y = H // 2
        #     draw_score('Game Over', W // 2 - 70, H // 2 - 10)
        else:
            display.blit(self.image, self.rect)
doodle = Player()
class BasePlatform(Sprite):
    def on_collision(self, player):
        player.speed = JUMP

    def update(self):
        if self.rect.top > H:
            self.kill()

    def attach_bonus(self):
        if random.randint(0, 100) > 50:
            Bonus = random.choice([Spring,kol,kaka])
            obj = Bonus(self)
            platforms.add(obj)

class NormalPlatform(BasePlatform):
    def __init__(self, x, y):
        super().__init__(x, y, 'cartinki/resize/oblachko (1).png')
# class SpringPlatform(BasePlatform):
#
# class BreakablePlatform(BasePlatform):
#
# class MovingPlatform(BasePlatform):
platforms = pg.sprite.Group()
class BaseBonus(Sprite):
    def __init__(self, image_path, plat: 'BasePlatform'):
        img = pg.image.load(image_path)
        w = img.get_width()
        h = img.get_height()
        rect = plat.rect
        x = random.randint(rect.left + w // 2, rect.right - w// 2)
        y = rect.top - h // 2
        super().__init__(x, y, image_path)
        self.platform = plat
        self.dx = self.rect.x - self.platform.rect.x

    def on_collision(self, player):
        global score
        score += 1000
        self.kill()

    def update(self):
        self.rect.x = self.platform.rect.x + self.dx
        if self.platform.dead:
            self.kill()
class Spring(BaseBonus):
    def __init__(self, plat):
        super().__init__('cartinki/img2/img/spring.png', plat)
    def on_collision(self, player):
        player.speed = -50
        self.image = pg.image.load('cartinki/img2/img/spring_1.png')
class kol(BaseBonus):
    def __init__(self,plat):
        super().__init__("cartinki/resize/kolbasa.png",plat)
    def on_collision(self, player):
        global score
        score += 3
        self.kill()
class kaka(BaseBonus):
    def __init__(self,plat):
        super().__init__("cartinki/resize/kakaas.png",plat)
    def on_collision(self, player):
        player.speed = 25
        time.sleep(0.2)
        player.speed = 0
class BaseEnemy(Sprite):
    def update(self):
        if self.rect.y > H:
            self.kill()
    def on_collision(self, player):
         player.kill()
class Hole(BaseEnemy):
    def __init__(self, x, y):
        super().__init__(x, y, 'cartinki/img2/img/enemy_hole.png')
enemies = pg.sprite.Group()
def spawn_enemy(delay):
    if delay > 5000:
        delay = 0
        Enemy = random.choice([Hole])# после реализации остальных классов их нужно будет добавить в функцию спавна
        x = random.randint(0, W - 80)
        e = Enemy(x, -H)
        enemies.add(e)
    return delay

def spawn_platform():
    platform = platforms.sprites()[-1]
    y = platform.rect.y - random.randint(MIN_GAP, MAX_GAP)
    x = random.randint(0, W - PLATFORM_WIDTH)
    types = [
    # MovingPlatform,# BreakablePlatform, # SpringPlatform,
    NormalPlatform  ]
    Plat = random.choice(types)
    platform = Plat(x, y)
    platform.attach_bonus()
    platforms.add(platform)
platform = NormalPlatform(W // 2 - PLATFORM_WIDTH // 2, H - 50)
platforms.add(platform)

def is_top_collision(player: Player, platform: BasePlatform):
    if player.rect.colliderect(platform.rect):
        if player.speed > 0:
            if player.rect.bottom < platform.rect.bottom:
                platform.on_collision(player)


def reset():
    global doodle,platforms,enemies,score
    score = 0
    doodle = Player()
    platforms.empty()
    enemies.empty()
    platform = NormalPlatform(W // 2 - PLATFORM_WIDTH // 2, H - 50)
    platforms.add(platform)
def main():
    reset()
    passed_time = 0  # 3
    while True:
                #1
                for e in pg.event.get():
                        if e.type == pg.QUIT:
                                return
                #2
                doodle.update()
                platforms.update()
                enemies.update()
                if len(platforms) < 25:
                    spawn_platform()
                hit_enemy = pg.sprite.spritecollide(doodle, enemies, False)  # 1
                if hit_enemy:  # 1
                    doodle.kill()  # 1
                if doodle.speed < 0 and doodle.rect.bottom < H / 2:
                    ...
                for e in enemies:  # 2
                    e.rect.y -= doodle.speed  # 2
                passed_time = spawn_enemy(passed_time)  # 3

                if pg.sprite.spritecollide(doodle,platforms,False, collided=is_top_collision):
                    doodle.speed = JUMP
                if doodle.speed < 0 and doodle.rect.bottom < H / 2:
                    doodle.rect.y -= doodle.speed
                    global score
                    score += 0.050
                    for platform in platforms:
                        platform.rect.y -= doodle.speed

                #3
                display.blit(derevnaaa,(0,0))
                platforms.draw(display)
                doodle.draw()
                draw_score()
                enemies.draw(display)  # 4
                pg.display.update()
                passed_time += pg.time.delay(1000 // 60)

def show_end_screen():
    end_menu = pygame_menu.Menu('Игра окончена', W, H,
    theme=pygame_menu.themes.THEME_DARK)
    end_menu.add.label(f'Всего очков: {int(score)}', font_size=30)
    end_menu.add.button('Заново', main)
    end_menu.add.button('Выйти', pygame_menu.events.EXIT)
    end_menu.mainloop(display)
def show_start_screen():
    menu = pygame_menu.Menu('Doodle Jump', W, H,
    theme=pygame_menu.themes.THEME_DARK)
    menu.add.button('Начать', main)
    menu.add.button('Выйти', pygame_menu.events.EXIT)
    menu.mainloop(display)
if __name__ == '__main__':
 show_start_screen()
