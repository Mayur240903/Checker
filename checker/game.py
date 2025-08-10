import pygame
from .constants import RED, WHITE, BLUE, SQUARE_SIZE
from checker.board import Board
from .performance_tracker import PerformanceTracker
import json
import time

class Game:
    def __init__(self, win):
        self._init()
        self.win = win
        self.performance_tracker = PerformanceTracker()

    def _init(self):
        self.selected = None
        self.board = Board()
        self.turn = RED
        self.valid_moves = {}
        self.move_count = 0
        self.game_states = []

    def update(self):
        self.board.draw(self.win)
        self.draw_valid_moves(self.valid_moves)
        pygame.display.update()

    def winner(self):
        return self.board.winner()

    def reset(self):
        self._init()

    def select(self, row, col):
        if self.selected:
            result = self._move(row, col)
            if not result:
                self.selected = None
                self.select(row, col)
        
        piece = self.board.get_piece(row, col)
        if piece != 0 and piece.color == self.turn:
            self.selected = piece
            self.valid_moves = self.board.get_valid_moves(piece)
            return True
            
        return False

    def _move(self, row, col):
        move_start_time = time.time()
        piece = self.board.get_piece(row, col)
        if self.selected and piece == 0 and (row, col) in self.valid_moves:
            self.board.move(self.selected, row, col)
            skipped = self.valid_moves[(row, col)]
            if skipped:
                self.board.remove(skipped)
                self.performance_tracker.record_capture('player' if self.turn == RED else 'ai')
            self.change_turn()
            move_end_time = time.time()
            self.performance_tracker.record_move('player' if self.turn == RED else 'ai', move_end_time - move_start_time)
            self.move_count += 1
            self._update_performance_data()
            self.store_game_state()
            return True
        return False

    def ai_move(self, board):
        ai_move_start_time = time.time()
        self.board = board
        self.change_turn()
        ai_move_end_time = time.time()
        self.performance_tracker.record_move('ai', ai_move_end_time - ai_move_start_time)
        self.move_count += 1
        self._update_performance_data()
        self.store_game_state()

    def _update_performance_data(self):
        self.performance_tracker.update_pieces('player', self.board.red_left)
        self.performance_tracker.update_pieces('ai', self.board.white_left)
        self.performance_tracker.update_kings('player', self.board.red_kings)
        self.performance_tracker.update_kings('ai', self.board.white_kings)

    def change_turn(self):
        self.valid_moves = {}
        self.turn = WHITE if self.turn == RED else RED

    def draw_valid_moves(self, moves):
        for move in moves:
            row, col = move
            pygame.draw.circle(self.win, BLUE, (col * SQUARE_SIZE + SQUARE_SIZE//2, row * SQUARE_SIZE + SQUARE_SIZE//2), 15)

    def get_board(self):
        return self.board

    def end_game(self):
        self.performance_tracker.print_performance_metrics()
        self.save_game_states()

    def store_game_state(self):
        state = {
            'move_number': self.move_count,
            'turn': 'RED' if self.turn == RED else 'WHITE',
            'board_state': self.board_to_dict(),
            'red_left': self.board.red_left,
            'white_left': self.board.white_left,
            'red_kings': self.board.red_kings,
            'white_kings': self.board.white_kings,
            'performance_data': self.performance_tracker.get_performance_metrics()
        }
        self.game_states.append(state)

        if self.move_count % 10 == 0:
            self.save_game_states()

    def board_to_dict(self):
        board_dict = {}
        for row in range(len(self.board.board)):
            for col in range(len(self.board.board[row])):
                piece = self.board.board[row][col]
                if piece != 0:
                    board_dict[f"{row},{col}"] = {
                        'color': 'RED' if piece.color == RED else 'WHITE',
                        'king': piece.king
                    }
        return board_dict

    def save_game_states(self):
        filename = f"game_states_{self.move_count}.json"
        with open(filename, 'w') as f:
            json.dump(self.game_states, f, indent=2)
        print(f"Game states saved to {filename}")

    def check_no_moves(self):
        for piece in self.board.get_all_pieces(self.turn):
            if self.board.get_valid_moves(piece):
                return False
        return True

    def check_game_over(self):
        if self.board.winner() is not None:
            return True
        if self.check_no_moves():
            return True
        return False