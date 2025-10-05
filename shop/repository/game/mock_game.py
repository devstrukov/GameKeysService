from abc import ABC
from typing import Dict, Union

from domain.game import Game
from repository.game.game_interface import GameRepositoryInterface


class MockGameRepository(GameRepositoryInterface):
    def get_games(self) -> Dict[int, Game]:
        game_first = Game(
            'Serious sam',
            'Old First-person shooter',
            18,
            True
        )

        game_second = Game(
            'Age of Empires II',
            'Popular Real-time strategy game',
            12,
            False
        )

        return {
            1: game_first,
            2: game_second
        }

    def get_game_info(self, game_id: int) -> Union[Game, None]:
        games = self.get_games()

        if game_id not in games:
            return None

        return games[game_id]

