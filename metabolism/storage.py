import sqlite3
import logging

class MetabolicStorage:
    """
    SQLite persistence for Mycelium-FS state.
    """
    def __init__(self, db_path="mycelium.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS organism_state (
                        id INTEGER PRIMARY KEY,
                        energy REAL,
                        generation INTEGER,
                        ticks INTEGER,
                        status TEXT
                    )
                """)
        except Exception as e:
            logging.error(f"DB init failed: {e}")

    def save_state(self, energy, generation, ticks, status):
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute("REPLACE INTO organism_state (id, energy, generation, ticks, status) VALUES (1, ?, ?, ?, ?)",
                            (energy, generation, ticks, status))
        except Exception as e:
            logging.error(f"DB save failed: {e}")
