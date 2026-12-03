from pathlib import Path
from statistics import Statistics

from mcp.server import MCPServer

from player_reader import PlayerReader
from query_parser import parse

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


def _log_tool_call(tool_name: str, **arguments: str | int) -> None:
    log_path = Path(__file__).resolve().parent.parent / "mcp.log"
    formatted_arguments = ", ".join(
        f"{name}={value!r}" for name, value in arguments.items()
    )
    with log_path.open("a", encoding="utf-8") as log_file:
        log_file.write(f"{tool_name}({formatted_arguments})\n")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    _log_tool_call("top_scorers", how_many=how_many)
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return players on a team, specified by its abbreviation (for example, NYR or EDM)."""
    _log_tool_call("team_players", team=team)
    return [str(player) for player in stats.team(team)]


@mcp.tool()
def query_players(query: str) -> list[str]:
    """Query NHL player statistics for the 2024-25 season.
        Use this tool when the user asks which players meet conditions
        on their team, goals, assists or points.
        For example, Colorado is COL and Edmonton is EDM.

    Use conditions such as ``team = NYR``, ``goals >= 10``, and
    ``goals < 20``. Combine conditions with ``and`` and ``or``; ``and``
    binds more tightly than ``or``. Parentheses are not supported.

    Example: ``team = NYR and goals >= 10 and goals < 20``
    """
    _log_tool_call("query_players", query=query)
    return [str(player) for player in stats.matches(parse(query))]


if __name__ == "__main__":
    mcp.run()
