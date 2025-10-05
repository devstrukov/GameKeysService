class Game:
    def __init__(self, name, description: str, min_age: int, available: bool) -> None:
        self.__name = name
        self.__description = description
        self.__min_age = min_age
        self.__available = available

    def get_name(self) -> str:
        return self.__name

    def get_description(self) -> str:
        return self.__description

    def get_min_age(self) -> int:
        return self.__min_age

    def get_is_available(self) -> bool:
        return self.__available
