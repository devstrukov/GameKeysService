from typing import Dict
from domain.game import Game


class GamesResponse:
    def __init__(self, games: Dict[int, Game]) -> None:
        self.__response = {}

        for game_id in games:
            game = games[game_id]
            self.__response[game_id] = {
            'game': game.get_name(),
            'desc': game.get_description(),
            'min_age': game.get_min_age(),
            'is_available': game.get_is_available(),
        }

    def get_response(self) -> Dict[int, Game]:
        return self.__response