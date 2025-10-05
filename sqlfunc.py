import os
import re
import logging
from typing import Optional, List, Dict, Any
import pymysql
import asyncio

logger = logging.getLogger(__name__)
logger.addHandler(logging.NullHandler())


def sqlconnect():
    """Create and return a pymysql connection using environment variables.

    Required env vars: DB_HOST, DB_USER, DB_PASSWORD, DB_NAME, DB_PORT
    """
    timeout = 10
    host = os.environ.get("DB_HOST")
    user = os.environ.get("DB_USER")
    password = os.environ.get("DB_PASSWORD")
    db = os.environ.get("DB_NAME")
    port = os.environ.get("DB_PORT")
    
    if not all([host, user, password, db, port]):
        raise RuntimeError(
            "Database connection settings are missing. Please set DB_HOST, DB_USER, DB_PASSWORD, DB_NAME and DB_PORT environment variables."
        )

    return pymysql.connect(
        host=host,
        user=user,
        password=password,
        db=db,
        port=int(port),
        charset="utf8mb4",
        connect_timeout=timeout,
        read_timeout=timeout,
        write_timeout=timeout,
        cursorclass=pymysql.cursors.DictCursor,
    )


# In-memory cache/list of role reacts loaded at startup
rolemsgBIG: List[Dict[str, Any]] = []


def update_player_balance(new_balance: int, player_id: str) -> None:
    """Update player's coin balance using a parameterized query."""
    con = sqlconnect()
    try:
        with con.cursor() as cur:
            cur.execute(
                "UPDATE player_coins SET coins = %s WHERE player_id = %s",
                (new_balance, player_id),
            )
        con.commit()
    finally:
        con.close()


def player_exists(player_id: str) -> bool:
    """Return True if a player row exists in player_coins."""
    con = sqlconnect()
    try:
        with con.cursor() as cur:
            cur.execute("SELECT 1 FROM player_coins WHERE player_id = %s LIMIT 1", (player_id,))
            row = cur.fetchone()
            return row is not None
    finally:
        con.close()


def get_player_balance(player_id: str) -> Optional[int]:
    """Return player's coin balance or None if not found."""
    con = sqlconnect()
    try:
        with con.cursor() as cur:
            cur.execute("SELECT coins FROM player_coins WHERE player_id = %s", (player_id,))
            row = cur.fetchone()
            if not row:
                return None
            return int(row.get("coins", 0))
    finally:
        con.close()


_identifier_re = re.compile(r"^[A-Za-z0-9_]+$")


def _validate_identifier(name: str) -> None:
    if not _identifier_re.match(name):
        raise ValueError("Invalid identifier; only letters, numbers and underscores are allowed")


def check_if_exists_player_stats(player_id: str, table: str) -> bool:
    """Check whether a row exists in the given stats table for discord_id=player_id.

    The table name is validated to avoid SQL injection.
    """
    _validate_identifier(table)
    con = sqlconnect()
    try:
        with con.cursor() as cur:
            sql = f"SELECT 1 FROM {table} WHERE discord_id = %s LIMIT 1"
            cur.execute(sql, (player_id,))
            return cur.fetchone() is not None
    finally:
        con.close()


def update_data(req: str, column: str, data: Any, table: str) -> None:
    """Safely update a single column in a table for a particular discord_id.

    Column and table names are validated; value is parameterized.
    """
    if data is None:
        logger.debug("update_data: data is None; skipping update for %s", req)
        return
    _validate_identifier(column)
    _validate_identifier(table)

    con = sqlconnect()
    try:
        with con.cursor() as cur:
            sql = f"UPDATE {table} SET {column} = %s WHERE discord_id = %s"
            cur.execute(sql, (data, req))
        con.commit()
        logger.debug("Updated %s.%s for %s", table, column, req)
    finally:
        con.close()


def check_if_exists_role_msg(message_id: str) -> bool:
    con = sqlconnect()
    try:
        with con.cursor() as cur:
            cur.execute("SELECT 1 FROM react_role WHERE message = %s LIMIT 1", (message_id,))
            return cur.fetchone() is not None
    finally:
        con.close()


def load_role_reacts() -> None:
    """Load all react_role rows into the in-memory list `rolemsgBIG`.

    Each row is converted to a dict. Existing cache is cleared before loading.
    """
    con = sqlconnect()
    try:
        with con.cursor() as cur:
            cur.execute("SELECT * FROM react_role")
            rows = cur.fetchall()
            rolemsgBIG.clear()
            for row in rows:
                rolemsgBIG.append(row)
            logger.info("Loaded %d role reacts", len(rolemsgBIG))
    finally:
        con.close()


# Compatibility wrappers for legacy code (keeps original function names)
def check_if_exists(player_id: str) -> bool:
    """Backward-compatible wrapper for player_exists()."""
    return player_exists(str(player_id))


def update_balance(new_balance: int, player_id: str) -> None:
    """Backward-compatible wrapper for update_player_balance()."""
    return update_player_balance(new_balance, str(player_id))


def valid_bet(player_id, bet, channel):
    """Backward-compatible wrapper for original valid_bet behaviour.

    Returns False and (attempts to) send an ephemeral message if bet > balance.
    Otherwise returns the player's balance (int).
    """
    try:
        balance = get_player_balance(str(player_id))
    except Exception:
        balance = None

    if balance is None:
        balance = 0

    if bet > balance:
        # Try to send an ephemeral message. Schedule the coroutine if necessary.
        send_coro = None
        try:
            send_coro = channel.response.send_message(f"You don't have enough coins to bet that much, you only have {balance} coins", ephemeral=True)
        except Exception:
            # fallback to a plain send if available
            try:
                send_coro = channel.send(f"You don't have enough coins to bet that much, you only have {balance} coins")
            except Exception:
                send_coro = None

        if asyncio.iscoroutine(send_coro):
            try:
                asyncio.create_task(send_coro)
            except Exception:
                pass

        return False
    else:
        return balance