from abc import ABC, abstractmethod
from typing import Dict, Union
from domain.game import Game


class GameRepositoryInterface(ABC):
    @abstractmethod
    def get_games(self) -> Dict[int, Game]:
        pass

    @abstractmethod
    def get_game_info(self, game_id: int) -> Union[Game, None]:
        pass