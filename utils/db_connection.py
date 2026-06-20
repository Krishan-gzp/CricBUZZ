import os

import pandas as pd
import psycopg2
import requests
from dotenv import load_dotenv


load_dotenv()


def get_supabase_url() -> str:
    return (
        os.getenv("SUPABASE_URL")
        or os.getenv("NEXT_PUBLIC_SUPABASE_URL")
        or ""
    ).rstrip("/")


def get_supabase_key() -> str:
    return os.getenv("SUPABASE_PUBLISHABLE_KEY") or os.getenv("NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY") or ""


def get_database_url() -> str:
    return os.getenv("DATABASE_URL", "")


def supabase_headers(extra_headers: dict | None = None) -> dict:
    key = get_supabase_key()
    headers = {
        "apikey": key,
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
    }
    if extra_headers:
        headers.update(extra_headers)
    return headers


def supabase_request(method: str, path: str, **kwargs):
    url = get_supabase_url()
    key = get_supabase_key()
    if not url or not key:
        raise ValueError("Add SUPABASE_URL and SUPABASE_PUBLISHABLE_KEY in `.env`.")

    response = requests.request(
        method,
        f"{url}/rest/v1/{path.lstrip('/')}",
        headers=supabase_headers(kwargs.pop("headers", None)),
        timeout=20,
        **kwargs,
    )
    response.raise_for_status()
    if response.text:
        return response.json()
    return []


def table_exists(table_name: str) -> bool:
    try:
        supabase_request("GET", table_name, params={"select": "*", "limit": "1"})
        return True
    except Exception:
        return False


def read_table(table_name: str, limit: int = 100) -> pd.DataFrame:
    try:
        rows = supabase_request("GET", table_name, params={"select": "*", "limit": str(limit)})
        return pd.DataFrame(rows)
    except Exception:
        return pd.DataFrame()


def count_table(table_name: str) -> int:
    try:
        rows = supabase_request("GET", table_name, params={"select": "*"})
        return len(rows)
    except Exception:
        return 0


def test_connection():
    try:
        supabase_request("GET", "players", params={"select": "id", "limit": "1"})
        return True, "Connected to Supabase REST database API."
    except requests.HTTPError as exc:
        if exc.response is not None and exc.response.status_code == 404:
            return (
                False,
                "Supabase is reachable, but `players` was not found in the Data API. "
                "Create the table using the SQL in README.md.",
            )
        return False, f"Supabase connection failed: {exc}"
    except Exception as exc:
        return False, f"Supabase connection failed: {exc}"


def get_postgres_connection():
    database_url = get_database_url()
    if not database_url:
        raise ValueError("Raw SQL needs DATABASE_URL. Supabase URL + publishable key only supports REST table access.")
    return psycopg2.connect(database_url)


def run_select_query(query: str) -> pd.DataFrame:
    if get_database_url():
        with get_postgres_connection() as conn:
            return pd.read_sql_query(query, conn)

    normalized = " ".join(query.strip().lower().split())
    if normalized == "select * from players order by id desc;":
        return get_players()
    if normalized == "select * from players where country = 'india';":
        rows = supabase_request("GET", "players", params={"select": "*", "country": "eq.India"})
        return pd.DataFrame(rows)
    if normalized == "select role, count(*) as total_players from players group by role;":
        players = get_players()
        if players.empty:
            return pd.DataFrame(columns=["role", "total_players"])
        return players.groupby("role", as_index=False).size().rename(columns={"size": "total_players"})
    if normalized == "select name, country, role, runs from players order by runs desc limit 10;":
        rows = supabase_request(
            "GET",
            "players",
            params={"select": "name,country,role,runs", "order": "runs.desc", "limit": "10"},
        )
        return pd.DataFrame(rows)

    raise ValueError("Custom SQL requires DATABASE_URL. With only Supabase URL/key, use the sample queries.")


def setup_players_table():
    ok, message = test_connection()
    if not ok:
        raise ValueError(
            f"{message}. Create the `players` table in Supabase first using the SQL from README.md."
        )


def get_players() -> pd.DataFrame:
    rows = supabase_request("GET", "players", params={"select": "*", "order": "id.desc"})
    return pd.DataFrame(rows)


def insert_player(name: str, country: str, role: str, runs: int, wickets: int):
    supabase_request(
        "POST",
        "players",
        headers={"Prefer": "return=representation"},
        json={"name": name, "country": country, "role": role, "runs": runs, "wickets": wickets},
    )


def update_player(player_id: int, runs: int, wickets: int):
    supabase_request(
        "PATCH",
        "players",
        params={"id": f"eq.{player_id}"},
        headers={"Prefer": "return=representation"},
        json={"runs": runs, "wickets": wickets},
    )


def delete_player(player_id: int):
    supabase_request("DELETE", "players", params={"id": f"eq.{player_id}"})


def execute_query(query: str) -> pd.DataFrame:
    """Execute a SELECT query using raw PostgreSQL connection."""
    try:
        if not get_database_url():
            raise ValueError("DATABASE_URL environment variable is not set.")
        with get_postgres_connection() as conn:
            return pd.read_sql_query(query, conn)
    except Exception as e:
        raise Exception(f"Query execution failed: {str(e)}")
