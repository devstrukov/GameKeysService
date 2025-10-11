from domain.game import Game
from repository.game.game_repository_interface import GameRepositoryInterface

from component.games_filter_interface import GamesFilterInterface


class GameService:
    def __init__(self, repository: GameRepositoryInterface) -> None:
        self.__repository = repository

    def get_games(self, games_filter: GamesFilterInterface):
        return self.__repository.get_games(games_filter)

    def get_game(self, game_id: int) -> Game:
        return self.__repository.get_game_info(game_id)