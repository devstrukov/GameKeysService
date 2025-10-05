from typing import Union


class Key:
    def __init__(self, game_id: int, key: str, owner_id: Union[int, None]) -> None:
        self.__game_id = game_id
        self.__key = key
        self.__owner_id = owner_id

    def get_game_id(self) -> int:
        return self.__game_id

    def get_key(self) -> str:
        return self.__key

    def get_owner_id(self) -> int:
        return self.__owner_id
