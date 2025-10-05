from decimal import Decimal

class Order:
    def __init__(self, game_id: int, amount, fee: Decimal,
                       status: str, created_at, updated_at: int) -> None:
        self.__game_id = game_id
        self.__amount = amount
        self.__fee = fee
        self.__status = status
        self.__created_at = created_at
        self.__updated_at = updated_at

    def get_game_id(self) -> int:
        return self.__game_id

    def get_amount(self) -> Decimal:
        return self.__amount

    def get_fee(self) -> Decimal:
        return self.__fee

    def get_status(self) -> str:
        return self.__status

    def get_created_at(self) -> int:
        return self.__created_at

    def get_updated_at(self) -> int:
        return self.__updated_at
