import pygame
from checker.constants import WIDTH, HEIGHT, SQUARE_SIZE, RED, WHITE
from checker.game import Game
from minimax.algorithm import minimax

FPS = 60

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Checkers')

def get_row_col_from_mouse(pos):
    x, y = pos
    row = y // SQUARE_SIZE
    col = x // SQUARE_SIZE
    return row, col

def main():
    run = True
    clock = pygame.time.Clock()
    game = Game(WIN)

    while run:
        clock.tick(FPS)
        
        if game.turn == WHITE:
            value, new_board = minimax(game.get_board(), 4, WHITE, game)
            game.performance_tracker.record_predicted_winning_move()
            game.ai_move(new_board)
            if game.winner() == WHITE:
                game.performance_tracker.record_actual_winning_move()
            game.performance_tracker.record_ai_decision(game.move_count, "minimax", "executed")

        if game.check_game_over():
            print(f"Game Over!")
            if game.winner():
                print(f"Winner: {game.winner()}")
            else:
                print("It's a draw! No more moves available.")
            game.end_game()
            run = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game.end_game()
                run = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                row, col = get_row_col_from_mouse(pos)
                game.select(row, col)

        game.update()
    
    pygame.quit()

main()