import os
import sys

# Prevent this script from shadowing the installed 'mcp' library
current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p) != current_dir]

import requests
from mcp.server.fastmcp import FastMCP


mcp = FastMCP("Pokemon MCP")

BASE_URL = "https://pokeapi.co/api/v2/pokemon"


def fetch_pokemon(identifier):
    response = requests.get(f"{BASE_URL}/{str(identifier).lower()}")

    if response.status_code != 200:
        return None

    return response.json()


@mcp.tool()
def get_pokemon(name: str) -> dict:
    """Get Pokemon details by name."""

    data = fetch_pokemon(name)

    if not data:
        return {"error": "Pokemon not found"}

    return {
        "name": data["name"],
        "id": data["id"],
        "height": data["height"],
        "weight": data["weight"],
        "types": [t["type"]["name"] for t in data["types"]],
        "abilities": [a["ability"]["name"] for a in data["abilities"]],
    }


@mcp.tool()
def get_stats(name: str) -> dict:
    """Get Pokemon base stats."""

    data = fetch_pokemon(name)

    if not data:
        return {"error": "Pokemon not found"}

    stats = {}

    for stat in data["stats"]:
        stats[stat["stat"]["name"]] = stat["base_stat"]

    return {
        "name": data["name"],
        "stats": stats
    }


@mcp.tool()
def compare_pokemon(first: str, second: str) -> dict:
    """Compare two Pokemon."""

    p1 = fetch_pokemon(first)
    p2 = fetch_pokemon(second)

    if not p1 or not p2:
        return {"error": "One or both Pokemon not found"}

    return {
        "pokemon1": {
            "name": p1["name"],
            "height": p1["height"],
            "weight": p1["weight"],
            "base_experience": p1["base_experience"]
        },
        "pokemon2": {
            "name": p2["name"],
            "height": p2["height"],
            "weight": p2["weight"],
            "base_experience": p2["base_experience"]
        }
    }


@mcp.tool()
def get_moves(name: str, limit: int = 10) -> dict:
    """Get first few moves of a Pokemon."""

    data = fetch_pokemon(name)

    if not data:
        return {"error": "Pokemon not found"}

    moves = [move["move"]["name"] for move in data["moves"][:limit]]

    return {
        "name": data["name"],
        "moves": moves
    }


@mcp.tool()
def get_pokemon_by_id(pokemon_id: int) -> dict:
    """Get Pokemon using its ID."""

    data = fetch_pokemon(pokemon_id)

    if not data:
        return {"error": "Pokemon not found"}

    return {
        "id": data["id"],
        "name": data["name"],
        "types": [t["type"]["name"] for t in data["types"]]
    }


if __name__ == "__main__":
    print("Starting Pokemon MCP Server...")
    mcp.run()
    