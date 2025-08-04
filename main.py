import pygame.sprite

from settings import *
from sprites import *
from groups import *
from support import *
from timer import *
from random import randint
class Game():
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        #GROUPS
        self.all_sprites = Allsprites()
        self.collision_sprites = pygame.sprite.Group()
        self.bullet_sprite = pygame.sprite.Group()
        self.enemy_sprites = pygame.sprite.Group()
        #load
        self.load_assets()
        self.setup()

        self.bee_timer = Timer(500,func=self.create_bee,autostart=True,repeat=True)


    def create_bee(self):
        Bee(self.bee_surf, ((self.level_width +WINDOW_WIDTH) , (randint(0,self.level_height))), (self.all_sprites,self.enemy_sprites),randint(300,600))

    def create_bullet(self,pos,direction,):
        x = pos[0] + direction *34 if direction == 1 else pos[0] + direction *34 - self.bullet_surf.get_width()
        Bullet(self.bullet_surf, (x,pos[1]), direction, self.all_sprites, self.bullet_sprite)

    def load_assets(self):
        self.player_frames = import_folder('images','player')
        self.bullet_surf = import_images('images', 'bullet', 'bullet')
        self.bee_surf = import_folder('images','enemies')




    def setup(self):
        tmx_world = load_pygame(join('data','map','world.tmx'))
        self.level_width = tmx_world.width*TILE_SIZE
        self.level_height = tmx_world.height*TILE_SIZE

        for x,y,image in tmx_world.get_layer_by_name('Main').tiles():
             self.sprite = Sprite((x*TILE_SIZE,y*TILE_SIZE),image,(self.all_sprites,self.collision_sprites))
        for x,y,image in tmx_world.get_layer_by_name('Decoration').tiles():
            Sprite((x*TILE_SIZE,y*TILE_SIZE),image,(self.all_sprites))
        for obj in tmx_world.get_layer_by_name('Entities'):
            if obj.name == 'Player':
                self.player = Player((obj.x,obj.y),self.all_sprites,self.collision_sprites,self.player_frames,self.create_bullet)

    def collision(self):
        for bullet in self.bullet_sprite:
            sprite_collision= pygame.sprite.spritecollide(bullet,self.enemy_sprites,False,pygame.sprite.collide_mask)
            if sprite_collision:
                bullet.kill()
                for sprite in sprite_collision:
                    sprite.destroy()
        if pygame.sprite.spritecollide(self.player,self.enemy_sprites,False,pygame.sprite.collide_mask):
            self.running = False

    def run(self):
        while self.running:
            dt = self.clock.tick(60)/1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False


            self.bee_timer.update()
            self.all_sprites.update(dt)
            self.collision()

            #draw
            self.display_surface.fill('#87CEFA')
            self.all_sprites.draw(self.player.rect.center)
            pygame.display.update()
        pygame.quit()
if __name__ ==  '__main__':
    game = Game()
    game.run()
