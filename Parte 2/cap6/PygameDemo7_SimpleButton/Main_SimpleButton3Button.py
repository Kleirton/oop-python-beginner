# 1 - Importando pacotes

import pygame
from pygame.locals import *
from SimpleButton import * 
import sys

# 2 - Definindo as constantes

cinza = (169, 169, 169)
janelaD = (640, 480)
qps = 30

# 3 - Inicializando o ambiente

pygame.init()
janela = pygame.display.set_mode(janelaD)
clock = pygame.time.Clock()

# 4 - Carregando recursos (assests)

# 5 - Instânciando as variáveis

oBotaoA = BotaoSimples(janela, (25, 30), 'imagens/buttonAUp.png', 'imagens/buttonADown.png')
oBotaoB = BotaoSimples(janela, (225, 30), 'imagens/buttonBUp.png', 'imagens/buttonBDown.png')
oBotaoC = BotaoSimples(janela, (440, 30), 'imagens/buttonCUp.png', 'imagens/buttonCDown.png')
listBotao = [oBotaoA, oBotaoB, oBotaoC]

# 6 - Loop Principal

while True:
    # 7 - Procurando por eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        for botao in listBotao:
            if botao.lidarEvento(evento):
                print('Você apertou um botão.')

    
    # 8 - Fazendo coisas por quadro

    # 9 - Limpando a tela para o próximo quadro

    janela.fill(cinza)

    # 10 - Desenhando elementos na tela

    for botao in listBotao:
        botao.desenhar()

    # 11 - Atuliznado a tela

    pygame.display.update()

    # 12 - Desacelerando as coisas

    clock.tick(qps)
