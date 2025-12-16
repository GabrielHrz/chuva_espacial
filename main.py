import pygame
from game import Game

if __name__ == "__main__":
    g = Game()
    g.mostrar_tela_start()

    while g.playing:
        g.novo_jogo()
        if g.ganhou:
            g.mostrar_tela_ganhador()
        else:
            g.mostrar_tela_game_over()

    pygame.quit()
