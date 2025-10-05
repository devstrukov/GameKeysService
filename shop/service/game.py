from domain.game import Game
from repository.game.game_interface import GameRepositoryInterface


class GameService:
    def __init__(self, repository: GameRepositoryInterface) -> None:
        self.__repository = repository

    def get_games(self):
        return self.__repository.get_games()

    def get_game(self, game_id: int) -> Game:
        return self.__repository.get_game_info(game_id)