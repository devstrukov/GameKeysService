from domain.game import Game


class GameResponse:
    def __init__(self, game: Game) -> None:
        self.__response = {
            'game': game.get_name(),
            'desc': game.get_description(),
            'min_age': game.get_min_age(),
            'is_available': game.get_is_available(),
        }

    def get_response(self) -> dict:
        return self.__response