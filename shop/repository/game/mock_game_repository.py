import fnmatch
from typing import Dict, Union

from component.games_filter_interface import GamesFilterInterface
from domain.game import Game
from repository.game.game_repository_interface import GameRepositoryInterface


class MockGameRepository(GameRepositoryInterface):
    def get_games(self, games_filter: Union[GamesFilterInterface, None] = None) -> Dict[int, Game]:
        output = {
            1: Game(
            'Serious sam',
            'Old First-person shooter',
            18,
            True
            ),
            2: Game(
            'Age of Empires II',
            'Popular Real-time strategy game',
            12,
            False
            )
        }

        if games_filter:
            output = games_filter.get_filtered_games(output)

        return output

    def get_game_info(self, game_id: int) -> Union[Game, None]:
        games = self.get_games()

        if game_id not in games:
            return None

        return games[game_id]
