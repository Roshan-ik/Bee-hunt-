from random import randint

import pygame.mask

from timer import *
from settings import *
from math import sin
class Sprite(pygame.sprite.Sprite):
    def __init__(self,pos,surf,*groups):
        super().__init__(*groups)
        self.image = surf
        self.rect = self.image.get_rect(topleft=pos)
class Bullet(Sprite):
    def __init__(self, surf, pos, direction, *groups):
        super().__init__(pos, surf, *groups)
        self.direction = direction
        self.speed = 850

        self.image = pygame.transform.flip(self.image,direction == -1,False)

    def update(self, dt):
        self.rect.x += self.direction * self.speed * dt

class animation_sprite(Sprite):
    def __init__(self,frames,pos,groups):
        self.frames,self.frame_index,self.animation_speed = frames,0,10
        super().__init__(pos,self.frames[self.frame_index],groups)
    def animate(self,dt):
        self.frame_index +=self.animation_speed* dt
        self.image = self.frames[int(self.frame_index) % len(self.frames)]
class Player(animation_sprite):
    def __init__(self,pos,groups,collision_sprites,frames,create_bullet):
        super().__init__(frames,pos,groups)
        self.create_bullet = create_bullet
        self.collision_sprites = collision_sprites
        self.direction = pygame.Vector2()
        self.speed = 400
        self.gravity = 50
        self.on_floor = False
        self.jump_pressed = False
        self.flip = True

        self.shoot_timer = Timer(500)



    def input(self):
        keys= pygame.key.get_pressed()
        self.direction.x = keys[pygame.K_RIGHT]-keys[pygame.K_LEFT]
        if keys[pygame.K_SPACE]:
            if self.on_floor and not self.jump_pressed:
                self.direction.y = -10
                self.jump_pressed = True
        else:
            self.jump_pressed = False
        if keys[pygame.K_s] and not self.shoot_timer:
            self.create_bullet(self.rect.center,-1 if self.flip else 1)
            self.shoot_timer.activate()


    def move(self,dt):
        self.rect.x += self.direction.x * self.speed * dt
        self.collision('Horizontal')
        self.direction.y += self.gravity * dt
        self.rect.y += self.direction.y * self.speed * dt
        self.collision('Vertical')




    def collision(self,direction):
        if direction == 'Vertical':
            self.on_floor = False  # reset on_floor before checking collisions

        for sprite in self.collision_sprites:
            if sprite.rect.colliderect(self.rect):
                if direction == 'Horizontal':
                    if self.direction.x > 0:
                        self.rect.right = sprite.rect.left
                    if self.direction.x < 0:
                        self.rect.left = sprite.rect.right
                if direction == 'Vertical':
                    if self.direction.y > 0:
                        self.rect.bottom = sprite.rect.top
                        self.on_floor = True
                        self.direction.y = 0
                    if self.direction.y < 0:
                        self.rect.top = sprite.rect.bottom
                        self.direction.y = 0

    def animate(self, dt):
        if self.direction.x:
            self.frame_index += self.animation_speed * dt
            self.flip = self.direction.x<0
        else:
            self.frame_index = 0
        self.image = self.frames[int(self.frame_index) % len(self.frames)]
        if self.direction.x < 0:
            self.image = pygame.transform.flip(self.image,self.flip,False)

    def update(self, dt):
        self.shoot_timer.update()
        self.input()
        self.move(dt)
        self.animate(dt)
class Enemy(animation_sprite):
    def __init__(self,frames,pos,groups,speed):
        super().__init__(frames,pos,groups)
        self.death_timer  = Timer(200,func= self.kill)
        self.speed = speed

    def destroy(self):
        self.death_timer.activate()
        self.animation_speed = 0
        self.image= pygame.mask.from_surface(self.image).to_surface()
        self.image.set_colorkey('black')


    def update(self,dt):
        self.death_timer.update()
        if not self.death_timer:
            self.move(dt)
            self.animate(dt)
        self.killed()



class Bee(Enemy):
    def __init__(self,frames,pos,groups,speed):
        super().__init__(frames,pos,groups,speed)
    def move(self,dt):
        self.rect.x -= self.speed*dt
        self.rect.y += sin(pygame.time.get_ticks()/ randint(500,600)) * randint(500,600) * dt
    def killed(self):
        if self.rect.right<= 0:
            self.kill()





