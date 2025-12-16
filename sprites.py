
import pygame
import random
import constantes

class Player(pygame.sprite.Sprite):
    def __init__(self, img_idle, img_run_left, img_run_right):
        super().__init__()
        self.img_idle = img_idle
        self.img_run_left = img_run_left
        self.img_run_right = img_run_right

        self.image = self.img_idle
        self.rect = self.image.get_rect()
        self.rect.midbottom = (constantes.LARGURA // 2, constantes.ALTURA - 20)
        self.vel = 5

    def update(self):
        teclas = pygame.key.get_pressed()
        movendo = False

        if teclas[pygame.K_LEFT]:
            self.rect.x -= self.vel
            self.image = self.img_run_left
            movendo = True

        if teclas[pygame.K_RIGHT]:
            self.rect.x += self.vel
            self.image = self.img_run_right
            movendo = True

        if not movendo:
            self.image = self.img_idle

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > constantes.LARGURA:
            self.rect.right = constantes.LARGURA


class Estrelas(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.img_aleatoria = random.randrange(6)
        if self.img_aleatoria == 0:
            self.image = pygame.transform.scale(
                pygame.image.load('imagens/estrela_amarela.png').convert(), (100, 100)
            )
            self.radius = 50
            self.tipo = "amarela"
        if self.img_aleatoria == 1:
            self.image = pygame.transform.scale(
                pygame.image.load('imagens/estrela_amarela.png').convert(), (50, 50)
            )
            self.radius = 25
            self.tipo = "amarela"
        if self.img_aleatoria == 2:
            self.image = pygame.transform.scale(
                pygame.image.load('imagens/estrela_amarela.png').convert(), (25, 25)
            )
            self.radius = 12
            self.tipo = "amarela"
        if self.img_aleatoria == 3:
            self.image = pygame.transform.scale(
                pygame.image.load('imagens/estrela_vermelha.png').convert(), (100, 100)
            )
            self.radius = 50
            self.tipo = "vermelha"
        if self.img_aleatoria == 4:
            self.image = pygame.transform.scale(
                pygame.image.load('imagens/estrela_vermelha.png').convert(), (50, 50)
            )
            self.radius = 25
            self.tipo = "vermelha"
        if self.img_aleatoria == 5:
            self.image = pygame.transform.scale(
                pygame.image.load('imagens/estrela_vermelha.png').convert(), (25, 25)
            )
            self.radius = 12
            self.tipo = "vermelha"

        self.image.set_colorkey(constantes.CORES['FONDO_ESTRELA'])
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(constantes.LARGURA - self.rect.width)
        self.rect.y = -self.rect.width
        self.velocidade_y = random.randrange(1, 10)

    def update(self):
        self.rect.y += self.velocidade_y
        if self.rect.top > constantes.ALTURA:
            self.rect.x = random.randrange(constantes.LARGURA - self.rect.width)
            self.rect.y = -self.rect.width
            self.velocidade_y = random.randrange(1, 10)
