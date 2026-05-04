import pygame

# Inicializando o Pygame
pygame.init()

# Definindo o tamanho da janela
LARGURA, ALTURA = 720, 720
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Meu primeiro jogo")

# Variável com a cor do fundo em RGB
COR_FUNDO = (30, 144, 255)  # Azul vibrante

# Loop principal do jogo
rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # Pintar o fundo da tela
    tela.fill(COR_FUNDO)

    # Atualizar a tela
    pygame.display.flip()

# Finalizar o Pygame
pygame.quit()