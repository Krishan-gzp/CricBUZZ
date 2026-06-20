import os
from urllib.parse import urlparse

import pandas as pd
import requests
from dotenv import load_dotenv

from utils.rapidapi_snippets import load_notebook_snippets


load_dotenv()

BASE_URL = os.getenv("CRICBUZZ_API_BASE_URL", "https://cricbuzz-cricket.p.rapidapi.com").rstrip("/")


def headers() -> dict[str, str]:
    return {
        "x-rapidapi-key": os.getenv("CRICBUZZ_API_KEY", ""),
        "x-rapidapi-host": os.getenv("CRICBUZZ_API_HOST", "cricbuzz-cricket.p.rapidapi.com"),
        "Content-Type": "application/json",
    }


def api_ready() -> tuple[bool, str]:
    key = os.getenv("CRICBUZZ_API_KEY", "")
    if not key or key == "your_cricbuzz_api_key":
        return False, "RapidAPI key missing"
    return True, "RapidAPI key configured"


def endpoint_from_notebook(title: str, fallback: str) -> str:
    for snippet in load_notebook_snippets():
        if snippet["title"] == title:
            return snippet["url"]
    return f"{BASE_URL}{fallback}"


def get_json(url: str, params: dict | None = None) -> dict:
    ready, message = api_ready()
    if not ready:
        raise ValueError(message)
    response = requests.get(url, headers=headers(), params=params, timeout=25)
    response.raise_for_status()
    return response.json()


def fetch_endpoint(title: str, fallback: str, params: dict | None = None) -> dict:
    return get_json(endpoint_from_notebook(title, fallback), params=params)


def live_matches() -> dict:
    return fetch_endpoint("GET matches/live", "/matches/v1/live")


def upcoming_matches() -> dict:
    return fetch_endpoint("GET matches/upcoming", "/matches/v1/upcoming")


def recent_matches() -> dict:
    return fetch_endpoint("GET matches/recent", "/matches/v1/recent")


def scorecard(match_id: str) -> dict:
    return get_json(f"{BASE_URL}/mcenter/v1/{match_id}/scard")


def match_info(match_id: str) -> dict:
    return get_json(f"{BASE_URL}/mcenter/v1/{match_id}")


def rankings(category: str, format_type: str) -> dict:
    return get_json(f"{BASE_URL}/stats/v1/rankings/{category}", params={"formatType": format_type})


def flatten_matches(payload: dict) -> pd.DataFrame:
    rows: list[dict] = []
    groups = payload.get("typeMatches") or payload.get("matchType") or []
    for group in groups:
        match_type = group.get("matchType", "")
        for series_item in group.get("seriesMatches", []):
            wrapper = series_item.get("seriesAdWrapper") or series_item
            series_name = wrapper.get("seriesName", "")
            for match in wrapper.get("matches", []):
                info = match.get("matchInfo", match)
                team1 = info.get("team1", {})
                team2 = info.get("team2", {})
                venue = info.get("venueInfo", {})
                rows.append(
                    {
                        "Match ID": info.get("matchId"),
                        "Match Name": info.get("matchDesc"),
                        "Match Type": info.get("matchFormat") or match_type,
                        "Series": series_name,
                        "Venue": venue.get("ground"),
                        "City": venue.get("city"),
                        "Team 1": team1.get("teamName"),
                        "Team 2": team2.get("teamName"),
                        "Status": info.get("status"),
                        "State": info.get("state"),
                    }
                )
    return pd.DataFrame(rows)


def flatten_rankings(payload: dict) -> pd.DataFrame:
    rows = payload.get("rank") or payload.get("rankings") or payload.get("player") or []
    normalized = []
    for item in rows:
        normalized.append(
            {
                "Rank": item.get("rank"),
                "Player": item.get("name") or item.get("playerName"),
                "Country": item.get("country"),
                "Rating": item.get("rating"),
                "Points": item.get("points"),
            }
        )
    return pd.DataFrame(normalized)


def scorecard_tables(payload: dict) -> tuple[pd.DataFrame, pd.DataFrame]:
    batting_rows: list[dict] = []
    bowling_rows: list[dict] = []
    for innings in payload.get("scoreCard", []):
        innings_name = innings.get("batTeamDetails", {}).get("batTeamName") or innings.get("inningsId")
        bat_team = innings.get("batTeamDetails", {})
        batsmen = bat_team.get("batsmenData", {})
        for batter in batsmen.values():
            batting_rows.append(
                {
                    "Innings": innings_name,
                    "Player": batter.get("batName"),
                    "Runs": batter.get("runs"),
                    "Balls": batter.get("balls"),
                    "Fours": batter.get("fours"),
                    "Sixes": batter.get("sixes"),
                    "Strike Rate": batter.get("strikeRate"),
                }
            )

        bowl_team = innings.get("bowlTeamDetails", {})
        bowlers = bowl_team.get("bowlersData", {})
        for bowler in bowlers.values():
            bowling_rows.append(
                {
                    "Innings": innings_name,
                    "Bowler": bowler.get("bowlName"),
                    "Overs": bowler.get("overs"),
                    "Maidens": bowler.get("maidens"),
                    "Runs": bowler.get("runs"),
                    "Wickets": bowler.get("wickets"),
                    "Economy": bowler.get("economy"),
                }
            )
    return pd.DataFrame(batting_rows), pd.DataFrame(bowling_rows)


def endpoint_catalog() -> pd.DataFrame:
    rows = []
    for snippet in load_notebook_snippets():
        parsed = urlparse(snippet["url"])
        rows.append({"Tab": snippet["title"], "Path": parsed.path, "URL": snippet["url"]})
    return pd.DataFrame(rows)
