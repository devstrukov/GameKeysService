from fastapi import FastAPI
from repository.game.mock_game_repository import MockGameRepository
from request.games_request import GamesRequest
from response.game_response import GameResponse
from service.game import GameService
from component.games_filter import GamesFilter
from response.games_response import GamesResponse

app = FastAPI()

@app.get("/game/{item_id}")
def read_item(item_id: int):
    repository = MockGameRepository()
    service = GameService(repository)
    game = service.get_game(item_id)

    if not game:
        return {"error": "game not found"}

    response = GameResponse(game)

    return response.get_response()

@app.post("/games")
def read_item(params: GamesRequest):
    games_filter = GamesFilter(params)
    print(games_filter.get_filter_name())
    repository = MockGameRepository()
    service = GameService(repository)
    games = service.get_games(games_filter)

    if not games:
        return {"error": "games not found"}

    response = GamesResponse(games)

    return response.get_response()