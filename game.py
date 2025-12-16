import pygame
import os
import random
import constantes
from sprites import Player, Estrelas


class Game:
    def __init__(self):
        #Criando a tela do jogo
        pygame.init()
        pygame.mixer.init()
        self.tela = pygame.display.set_mode((constantes.LARGURA, constantes.ALTURA))
        pygame.display.set_caption(constantes.TITULO_JOGO)
        self.carregar_arquivos()
        self.tocar_musica()
        self.relogio = pygame.time.Clock()
        self.playing = True
        self.ganhou = False
        self.tocar_musica()

        self.score = 0

    def novo_jogo(self):
        #Instancia as classes das sprites do jogo
        self.score = 0
        self.ganhou = False

        self.sprite_group = pygame.sprite.Group()
        self.estrelas_group = pygame.sprite.Group()

        #Jogador
        self.player = Player(self.img_idle, self.img_run_left, self.img_run_right)
        self.sprite_group.add(self.player)
        #Estrelas
        for _ in range (10):
            estrela = Estrelas()
            self.estrelas_group.add(estrela)


        self.rodar()

    def rodar(self):
        #lopp do jogo
        self.jogando = True
        while self.jogando:
            self.relogio.tick(constantes.FPS)
            self.eventos()
            self.atualizar_sprites()
            self.tela.blit(self.fondo, (0, 0))
            self.desenhar_sprites()
    def eventos(self):
        #Define os eventos do jogo
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                if self.jogando:
                    self.jogando = False
                self.playing = False

    def atualizar_sprites(self):
        self.estrelas_group.update()
        self.sprite_group.update()

        colisões = pygame.sprite.spritecollide(self.player, self.estrelas_group, False)
        for estrela in colisões:
            # mover la estrella recogida a una nueva posición arriba
            estrela.rect.x = random.randrange(constantes.LARGURA - estrela.rect.width)
            estrela.rect.y = -estrela.rect.height
            estrela.velocidade_y = random.randrange(1, 10)

            if estrela.tipo == "amarela":
                self.score += 1
            elif estrela.tipo == "vermelha":
                self.jogando = False

            if self.score > 15:
                self.jogando = False
                self.ganhou = True

    def desenhar_sprites(self):
        self.sprite_group.draw(self.tela)
        self.estrelas_group.draw(self.tela)
        #Desenhando as sprites

        texto_score = self.fonte.render(f"Score: {self.score}", True, constantes.CORES['WHITE'])
        rect_score = texto_score.get_rect()
        rect_score.top = 10  # margen superior
        rect_score.right = constantes.LARGURA - 10  # margen Direita
        self.tela.blit(texto_score, rect_score)
        pygame.display.flip()

    def tocar_musica(self):
        pygame.mixer.music.load(self.musica_inicio)
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)

    def carregar_arquivos(self):
        #Carregar os arquivos de audio e imagen
        directorio_imagens = os.path.join(os.getcwd(),'imagens')
        self.diretorio_audios = os.path.join(os.getcwd(),'audios')

        self.musica_inicio = os.path.join(self.diretorio_audios,"inicial.mp3")

        self.ruta_fonts = os.path.join("fonts","Montserrat-ExtraBold.ttf")
        self.ruta_fonts_titulo = os.path.join("fonts","Montserrat-ExtraBold.ttf")
        self.fonte = pygame.font.Font(self.ruta_fonts, 30)
        self.fonte_pequena = pygame.font.Font(self.ruta_fonts, 15)
        self.fonte_titulo = pygame.font.Font(self.ruta_fonts_titulo, 40)

        self.ruta_estrela_amarela = os.path.join("imagens","estrela_amarela.png")
        self.ruta_estrela_vermelha = os.path.join("imagens","estrela_vermelha.png")

        self.img_run_right = pygame.image.load(
            os.path.join(directorio_imagens, "CAT_against_wall.png")
        ).convert_alpha()

        self.img_idle = pygame.image.load(
            os.path.join(directorio_imagens, "CAT_run_1.gif")
        ).convert_alpha()

        # versión volteada para correr à direita
        self.img_run_left = pygame.transform.flip(self.img_run_right, True, False)

        self.fondo = self.image = pygame.image.load('imagens/fondo.jpg').convert()

        self.estrela_amarela = pygame.image.load('imagens/estrela_amarela.png')

        img_menu = pygame.image.load(os.path.join("imagens","fondo_menu.png")).convert()
        self.fondo_menu = pygame.transform.scale(img_menu, (constantes.LARGURA, constantes.ALTURA))


    def mostrar_tela_start(self):
        menu_ativo = True
        opcao_selecionada = 0
        while menu_ativo and self.playing:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    menu_ativo = False
                    self.playing = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        opcao_selecionada = (opcao_selecionada - 1) % 2

                    elif event.key == pygame.K_DOWN:
                        opcao_selecionada = (opcao_selecionada + 1) % 2

                    elif event.key == pygame.K_RETURN:

                        if opcao_selecionada == 0:
                            menu_ativo = False
                        elif opcao_selecionada == 1:
                            self.mostrar_tela_detalhes()

            self.tela.fill((0, 0, 0))  # por ahora negro

            cor_jogar = constantes.CORES['GREEN'] if opcao_selecionada == 0 else constantes.CORES['WHITE']
            cor_detalhes =  constantes.CORES['GREEN'] if opcao_selecionada == 1 else constantes.CORES['WHITE']
            cor_titulo = constantes.CORES['RED']

            texto_jogar = self.fonte.render("Presiona Enter Para iniciar",True, cor_jogar)
            texto_rect_jogar = texto_jogar.get_rect(center=(constantes.LARGURA // 2, constantes.ALTURA // 2))

            texto_detalhe = self.fonte.render("Detalhes", True, cor_detalhes)
            texto_rect_detalhe = texto_detalhe.get_rect(center=(constantes.LARGURA // 2, constantes.ALTURA // 2 + 50))

            texto_titulo = self.fonte_titulo.render("Chuva de Estrelas", False, cor_titulo)
            texto_rect_titulo = texto_titulo.get_rect(center=(constantes.LARGURA // 2, constantes.ALTURA // 2 - 120))

            self.tela.blit(texto_titulo,texto_rect_titulo)
            self.tela.blit(texto_jogar,texto_rect_jogar)
            self.tela.blit(texto_detalhe,texto_rect_detalhe)
            pygame.display.flip()

    def mostrar_tela_ganhador(self):
        game_win = True
        while game_win:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_win = False
                    self.playing = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        game_win = False
                    elif event.key == pygame.K_ESCAPE:
                        game_win = False
                        self.playing = False

            self.tela.fill(constantes.CORES['BLACK'])

            text_score = self.fonte.render(f"Score Total: {self.score} ", True, constantes.CORES['WHITE'])
            text_rect_score = text_score.get_rect(center=(constantes.LARGURA // 2, constantes.ALTURA // 2 - 30))

            texto_win = self.fonte_titulo.render("YOU WIN!", True, constantes.CORES['GREEN'])
            texto_rect_win = texto_win.get_rect(
                center=(constantes.LARGURA // 2, constantes.ALTURA // 2 - 80))

            texto_reiniciar = self.fonte_pequena.render(
                "Press ENTER para voltar a jogar | ESC para sair",True, constantes.CORES['WHITE']
            )
            texto_rect_reiniciar = texto_reiniciar.get_rect(center=(constantes.LARGURA // 2, constantes.ALTURA // 2 + 30)
            )

            self.tela.blit(texto_win, texto_rect_win)
            self.tela.blit(text_score, text_rect_score)
            self.tela.blit(texto_reiniciar,texto_rect_reiniciar)
            pygame.display.flip()


    def mostrar_tela_game_over(self):
        game_over = True
        while game_over:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = False
                    self.playing = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        game_over = False
                        self.playing = True
                    elif event.key == pygame.K_ESCAPE:
                        game_over = False
                        self.playing = False
            self.tela.fill(constantes.CORES['BLACK'])


            text_score = self.fonte.render(f"Score Total: {self.score} ", True, constantes.CORES['WHITE'])
            text_rect_score = text_score.get_rect(center=(constantes.LARGURA // 2, constantes.ALTURA // 2 - 30))

            texto_game_over = self.fonte_titulo.render("GAME OVER", True,constantes.CORES['RED'])
            texto_rect_game_over = texto_game_over.get_rect(center=(constantes.LARGURA // 2, constantes.ALTURA // 2 - 80))

            texto_reiniciar = self.fonte_pequena.render(
                "Press ENTER para voltar a jogar | ESC para sair", True, constantes.CORES['WHITE']
            )
            texto_rect_reiniciar = texto_reiniciar.get_rect(
                center=(constantes.LARGURA // 2, constantes.ALTURA // 2 + 30)
                )

            self.tela.blit(texto_reiniciar,texto_rect_reiniciar)
            self.tela.blit(texto_game_over,texto_rect_game_over)
            self.tela.blit(text_score,text_rect_score)
            pygame.display.flip()

    def mostrar_tela_detalhes(self):
        detalhes_ativo = True
        while detalhes_ativo and self.playing:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    detalhes_ativo = False
                    self.playing = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE or event.key == pygame.K_RETURN:
                        detalhes_ativo = False  # volver al menú

            self.tela.fill((0, 0, 0))

            linhas = [
                "Jogo: Chuva de Estrelas",
                "Objetivo: desviar das estrelas perigosas e",
                "pegar as estrelas boas para ganhar pontos.",
                "Controles: setas esquerda e direita para mover o jogador.",
                "Se uma estrela perigosa te atingir, perdes o jogo.",
                "Pressiona ENTER ou ESC para voltar ao menu."
            ]

            y = constantes.ALTURA // 2 - 60
            for linha in linhas:
                texto = self.fonte_pequena.render(linha, True, constantes.CORES['WHITE'])
                rect = texto.get_rect(center=(constantes.LARGURA // 2, y))
                self.tela.blit(texto, rect)
                y += 30

            pygame.display.flip()
