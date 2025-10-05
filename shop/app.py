from typing import Union

from fastapi import FastAPI

from repository.game.mock_game import MockGameRepository
from responses.game_response import GameResponse
from service.game import GameService

app = FastAPI()


# @app.get("/")
# def read_root():
#     return {"Hello": "World"}


@app.get("/game/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    repository = MockGameRepository()
    service = GameService(repository)
    game = service.get_game(item_id)

    if not game:
        return {"error": "game not found"}

    response = GameResponse(game)

    return response.get_response()