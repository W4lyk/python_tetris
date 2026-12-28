import pygame
from functions import *
pygame.init()
pygame.key.set_repeat(200, 50)
running = True
clock = pygame.time.Clock()
screen = pygame.display.set_mode((320, 640))
board = Board()
piece = Piece()
start_new = True
drop_timer = 0
while running:
    clock.tick(60)
    screen.fill((0, 0, 0))
    piece.strip()
    if start_new:
        piece = Piece()
        piece.strip()
        start_new = False
        board.wipe_1s()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #imput handeling
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT and piece.pos[1] + len(piece.piece[0]) < len(board.board[0]) and not piece.overlap(board, 1, 0):
                piece.pos[1] += 1
            elif event.key == pygame.K_LEFT and piece.pos[1] > 0 and not piece.overlap(board, -1, 0):
                    piece.pos[1] -= 1
            elif event.key == pygame.K_z:
                piece.rotate(1)
                piece.strip()
                if piece.pos[1] + len(piece.piece[0]) > len(board.board[0]):
                    shifted = piece.pos[1] + len(piece.piece[0]) - len(board.board[0])
                    piece.pos[1] = len(board.board[0]) - len(piece.piece[0])
                if piece.overlap(board):
                    piece.rotate(-1)
                    piece.pos[1] += shifted
                    piece.strip()
            elif event.key == pygame.K_x:
                piece.rotate(-1)
                piece.strip()
                if piece.overlap(board):
                    piece.rotate(1)
                    piece.strip()
    # gets rid of numbers over 2
    board.correct_nums()
    #moves piece down
    if piece.pos[0] + len(piece.piece) < len(board.board) and drop_timer == 12:
        piece.pos[0] += 1
        drop_timer = 0
        board.clear_lines()
    #updates
    board.wipe_1s()
    board.spawn(piece)
    #renders board
    for row in range(len(board.board)):
        for value in range(len(board.board[row])):
            if board.board[row][value] == 1:
                screen.blit(pygame.image.load(piece.sprite), (value * 32, row * 32))
            elif board.board[row][value] >= 2:
                screen.blit(pygame.image.load("blocks\\7.png"), (value * 32, row * 32))
    #renders board in terminal
    system("cls")
    for row in board.board:
        for value in row:
            print("[]" if value == 1 or value == 2 else "  ", end="|")
        print()
    #if should make new piece object
    if (piece.pos[0] + len(piece.piece) >= len(board.board) or piece.overlap(board, Down=1)):
        board.turn_permanent()
        start_new = True
    if board.board[0][5] == 2:
        print("GAME OVER!")
        running = False
    pygame.display.flip()
    drop_timer += 1
pygame.quit()