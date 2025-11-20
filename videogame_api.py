from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

FREE_TO_GAME_BASE = "https://www.freetogame.com/api"

@app.route("/api/games", methods=["GET"])
def get_games():
    # Accept optional query params for filtering
    platform = request.args.get("platform")
    category = request.args.get("category")
    sort_by = request.args.get("sort-by")

    params = {}
    if platform:
        params["platform"] = platform
    if category:
        params["category"] = category
    if sort_by:
        params["sort-by"] = sort_by

    response = requests.get(f"{FREE_TO_GAME_BASE}/games", params=params)
    if response.status_code != 200:
        return jsonify({"error": "Failed to fetch games"}), 500

    games = response.json()
    return jsonify(games)

@app.route("/api/games/<int:game_id>", methods=["GET"])
def get_game_by_id(game_id):
    response = requests.get(f"{FREE_TO_GAME_BASE}/game", params={"id": game_id})
    if response.status_code != 200:
        return jsonify({"error": "Game not found"}), 404
    return jsonify(response.json())

if __name__ == "__main__":
    app.run(debug=True, port=5000)
