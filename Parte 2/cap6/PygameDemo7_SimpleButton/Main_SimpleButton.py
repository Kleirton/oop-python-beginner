# 1 - Importando os pacotes

import pygame
from pygame.locals import *
import sys
from SimpleButton import *

# 2 - Definindo as constantes

preto = (0, 0, 0)
janelaD = (640, 480)
qps = 60

# 3 - Inicializnado o ambiente

pygame.init()
janela = pygame.display.set_mode(janelaD)
clock = pygame.time.Clock()

# 4 - Carregando recursos

# 5 - Instânciando variáveis

oBotao = BotaoSimples(janela, (150, 30), 
'imagens/buttonUp.png', 'imagens/buttonDown.png')

# 6 - Incializnado o Loop

while True:
    # 7 - Dectando eventos

    for evento in pygame.event.get():
        # Tratando eventos
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        # Tratando eventos relacionado ao botão
        if oBotao.lidarEvento(evento):
            print('Clicou no botão')

    # 8 - Fazendo coisas por frame

    # 9 - Limpando a tela

    janela.fill(preto)

    # 10 - Desenhando elementos na tela

    oBotao.desenhar()

    # 11 - Atulizando a tela

    pygame.display.update()

    # 12 - Desacelerando as coisas

    clock.tick(qps)
