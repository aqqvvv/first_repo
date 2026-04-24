from pygame import *
from random import randint
import time as timer

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, x, y, speed, size1, size2):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size1, size2))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def resept(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 620:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 15, 20)
        bullets.add(bullet)

lost = 0
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > 500:
            self.rect.y = -50
            self.rect.x = randint(5, 650)
            self.speed = randint(1, 3)
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

window = display.set_mode((700, 500))
display.set_caption('Shooter Game')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))
clock = time.Clock()


mixer.init()
mixer.music.load('space.ogg')
 #mixer.music.play()

rocket = Player('rocket.png', 350, 420, 7, 60, 70)
monsters = sprite.Group()
for i in range(5):
    monster = Enemy('ufo.png', randint(5, 650), 5, 1, 60, 40)
    monsters.add(monster)
bullets = sprite.Group()
#asteroids = sprite.Group()
#for i in range(3):
    #asteroid = Enemy('asteroid.png', randint(5, 650), 5, randint(1, 3), 65, 65)
    #asteroids.add(asteroid)

run = True
finish = False
count = 0
num_fire = 0
rel_time = False
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 8 and rel_time == False:
                    rocket.fire()
                    num_fire += 1
                if num_fire >= 8 and rel_time == False:
                    rel_time = True
                    time1 = timer.time()
    if finish != True:
        window.blit(background, (0,0))
        monsters.draw(window)
        monsters.update()
        rocket.resept()
        rocket.update()
        bullets.update()
        bullets.draw(window)
        #asteroids.draw(window)
        #asteroids.update()
        font.init()
        if rel_time:
            time2 = timer.time()
            if time2-time1 < 3:
                load = font.SysFont("Arial", 30).render('Wait, reload...', True, (255, 0, 0))
                window.blit(load, (560, 5))
            else:
                num_fire = 0
                rel_time = False
        sprites_list = sprite.groupcollide(monsters, bullets, True, True)
        for a in sprites_list:
            count += 1
            #mixer.Sound('fire.ogg').play()
            monster = Enemy("ufo.png", randint(5, 650), 5, 1, 60, 40)
            monsters.add(monster)
        count_text = font.SysFont("Arial", 35).render('Счёт:' + str(count), True, (255, 255, 255))
        lose_text = font.SysFont("Arial", 35).render('Пропущено:' + str(lost), True, (255, 255, 255))
        if count >= 10:
            finish = True
            win = font.SysFont("Arial", 70).render('YOU WIN', True, (255, 255, 255))
            window.blit(win, (200, 250))
        if lost >= 3 or sprite.spritecollide(rocket, monsters, False):
            finish = True
            lose = font.SysFont("Arial", 70).render('YOU LOSE!', True, (255, 0, 0 ))
            window.blit(lose, (200, 250))

    window.blit(lose_text, (5, 40))
    window.blit(count_text, (5, 10))
    display.update()
    clock.tick(60)
