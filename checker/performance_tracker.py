import time
from collections import defaultdict

class PerformanceTracker:
    def __init__(self):
        self.start_time = time.time()
        self.move_times = defaultdict(list)
        self.total_moves = 0
        self.pieces = {'player': 12, 'ai': 12}
        self.kings = {'player': 0, 'ai': 0}
        self.captures = {'player': 0, 'ai': 0}
        self.predicted_winning_moves = 0
        self.actual_winning_moves = 0
        self.ai_decisions = []

    def record_move(self, player, move_time):
        self.move_times[player].append(move_time)
        self.total_moves += 1

    def update_pieces(self, player, count):
        self.pieces[player] = count

    def update_kings(self, player, count):
        self.kings[player] = count

    def record_capture(self, player):
        self.captures[player] += 1

    def record_ai_decision(self, move_number, decision_type, outcome):
        self.ai_decisions.append({
            'move_number': move_number,
            'decision_type': decision_type,
            'outcome': outcome
        })

    def record_predicted_winning_move(self):
        self.predicted_winning_moves += 1

    def record_actual_winning_move(self):
        self.actual_winning_moves += 1

    def get_move_time_analysis(self, player):
        times = self.move_times[player]
        return {
            'avg': sum(times) / len(times) if times else 0,
            'max': max(times) if times else 0,
            'min': min(times) if times else 0
        }

    def get_game_strategy_effectiveness(self, player):
        opponent = 'ai' if player == 'player' else 'player'
        return {
            'captures': self.captures[player],
            'kings_created': self.kings[player],
            'remaining_pieces': self.pieces[player],
            'opponent_pieces_left': self.pieces[opponent]
        }

    def get_evaluation_function_accuracy(self):
        return (self.actual_winning_moves / self.predicted_winning_moves * 100) if self.predicted_winning_moves else 0

    def get_performance_metrics(self):
        return {
            "game_duration": f"{time.time() - self.start_time:.2f}",
            "total_moves": self.total_moves,
            "player_move_time_analysis": self.get_move_time_analysis('player'),
            "ai_move_time_analysis": self.get_move_time_analysis('ai'),
            "player_strategy_effectiveness": self.get_game_strategy_effectiveness('player'),
            "ai_strategy_effectiveness": self.get_game_strategy_effectiveness('ai'),
            "ai_evaluation_function_accuracy": f"{self.get_evaluation_function_accuracy():.2f}",
            "ai_decisions": self.ai_decisions
        }

    def print_performance_metrics(self):
        metrics = self.get_performance_metrics()
        print("\nPerformance Metrics for Checker Game")
        print("=====================================")
        for category, data in metrics.items():
            print(f"\n{category}:")
            if isinstance(data, dict):
                for key, value in data.items():
                    print(f"  {key}: {value}")
            elif isinstance(data, list):
                for item in data:
                    print(f"  {item}")
            else:
                print(f"  {data}")