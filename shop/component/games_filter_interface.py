from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Union, Dict

from domain.game import Game


class GamesFilterInterface(ABC):
    @abstractmethod
    def get_filter_name(self) -> Union[str, None]:
        pass

    @abstractmethod
    def get_filter_description(self) -> Union[str, None]:
        pass

    @abstractmethod
    def get_filter_min_age(self) -> Union[int, None]:
        pass

    @abstractmethod
    def get_filter_is_available(self) -> Union[bool, None]:
        pass

    @abstractmethod
    def get_filter_is_page(self) -> Union[bool, None]:
        pass

    def get_filtered_games(self, games: Dict[int, Game]) -> Dict[int, Game]:
        pass
