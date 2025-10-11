import fnmatch
from typing import Union, Dict
from component.games_filter_interface import GamesFilterInterface

from domain.game import Game
from request.games_request import GamesRequest


class GamesFilter(GamesFilterInterface):
    def __init__(self, params: Union[GamesRequest, None]) -> None:
        if params:
            self.__name = params.name
            self.__description = params.description
            self.__min_age = params.min_age
            self.__available = params.available
            self.__page = params.page

    def get_filter_name(self) -> Union[str, None]:
        return self.__name

    def get_filter_description(self) -> Union[str, None]:
        return self.__description

    def get_filter_min_age(self) -> Union[int, None]:
        return self.__min_age

    def get_filter_is_available(self) -> Union[bool, None]:
        return self.__available

    def get_filter_is_page(self) -> Union[int, None]:
        return self.__page

    def get_filtered_games(self, games: Dict[int, Game]) -> Dict[int, Game]:
        filter_name = self.get_filter_name()
        filter_description = self.get_filter_description()
        filter_min_age = self.get_filter_min_age()
        filter_is_available = self.get_filter_is_available()
        game_ids = list(games.keys())

        for game_id in game_ids:
            game = games[game_id]

            if filter_name is not None and filter_name not in game.get_name():
                del games[game_id]
                continue

            if filter_description is not None and filter_description not in game.get_description():
                del games[game_id]
                continue

            if filter_min_age is not None and filter_min_age < game.get_min_age():
                del games[game_id]
                continue

            if filter_is_available is not None and filter_is_available != game.get_is_available():
                del games[game_id]
                continue

        return games