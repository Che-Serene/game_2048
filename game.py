BOARD_WIDTH = 800
BOARD_HEIGHT = 800
NUM_GRID = 4
GRID_SIZE = BOARD_WIDTH//NUM_GRID
BG_COLOR = (187, 173, 160)
TILE_MARGIN = 3


import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((BOARD_WIDTH, BOARD_HEIGHT))
clock = pygame.time.Clock()
running = True

def draw_cell(screen, row, column, color) :
    rect = pygame.Rect(column*GRID_SIZE+TILE_MARGIN, row*GRID_SIZE+TILE_MARGIN, GRID_SIZE-TILE_MARGIN*2, GRID_SIZE-TILE_MARGIN*2)
    pygame.draw.rect(screen, color, rect)

def render_board(screen) :
    screen.fill(BG_COLOR)

    for row in range(NUM_GRID) :
        for column in range(NUM_GRID) :
            draw_cell(screen, row, column, (60,58,50))


while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill(BG_COLOR)

    # RENDER YOUR GAME HERE
    render_board(screen)
    
    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()