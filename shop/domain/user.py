from decimal import Decimal


class Order:
    def __init__(self, user_id: int, balance: Decimal) -> None:
        self.__user_id = user_id
        self.__balance = balance

    def get_user_id(self) -> int:
        return self.__user_id

    def get_balance(self) -> Decimal:
        return self.__balance
