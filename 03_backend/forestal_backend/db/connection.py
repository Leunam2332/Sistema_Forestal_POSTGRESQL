from __future__ import annotations

from contextlib import contextmanager

import psycopg

from forestal_backend.app.config import get_config


def get_connection():
    config = get_config()
    return psycopg.connect(config.db_conninfo)


@contextmanager
def connection_scope():
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def test_connection() -> tuple[bool, str]:
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT version();")
                version = cur.fetchone()
                return True, f"Conexión exitosa: {version[0]}"
    except Exception as exc:
        return False, f"Error de conexión: {exc}"