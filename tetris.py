import pygame
from functions import *
pygame.init()
pygame.key.set_repeat(600, 67)
running = True
clock = pygame.time.Clock()
screen = pygame.display.set_mode((320, 640))
board = Board()
piece = Piece()
start_new = True
drop_timer = 0
right_timer, left_timer = 4, 4
while running:
    clock.tick(60)
    screen.fill((0, 0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if start_new:
        piece = Piece()
        piece.transform()
        start_new = False
        board.wipe_1s()
    if pygame.key.get_pressed()[pygame.K_RIGHT] and piece.pos[1] + len(piece.piece[0]) < len(board.board[0]) and right_timer >= 12:
        piece.pos[1] += 1
        right_timer = 0
    elif pygame.key.get_pressed()[pygame.K_LEFT] and piece.pos[1] > 0 and left_timer >= 12:
        piece.pos[1] -= 1
        left_timer = 0
    board.correct_nums()
    if piece.pos[0] + len(piece.piece) < len(board.board) and drop_timer == 12:
        piece.pos[0] += 1
        drop_timer = 0
        board.clear_lines()
    board.wipe_1s()
    board.spawn(piece)
    system("cls")
    for row in board.board:
            for value in row:
                print(value, end="|")
            print()
    for row in range(len(board.board)):
        for value in range(len(board.board[row])):
            if board.board[row][value] == 1:
                screen.blit(pygame.image.load(piece.sprite), (value * 32, row * 32))
            elif board.board[row][value] >= 2:
                screen.blit(pygame.image.load("blocks\\7.png"), (value * 32, row * 32))
    if piece.pos[0] + len(piece.piece) >= len(board.board):
        board.turn_permanent()
        start_new = True
    pygame.display.flip()
    drop_timer += 1
    right_timer += 1
    left_timer += 1
pygame.quit()