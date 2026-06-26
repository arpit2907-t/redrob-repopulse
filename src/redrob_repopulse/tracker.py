import sqlite3
import os
from datetime import datetime

DB_PATH = "/Users/arpittaneja/redrob_repopulse/repopulse_history.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            code_hygiene INTEGER NOT NULL,
            architectural_depth INTEGER NOT NULL,
            security_posture INTEGER NOT NULL,
            overall_employability_delta INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def log_audit_result(code_hygiene, architectural_depth, security_posture, employability_delta):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    timestamp = datetime.now().isoformat()
    cursor.execute("""
        INSERT INTO audit_history (timestamp, code_hygiene, architectural_depth, security_posture, overall_employability_delta)
        VALUES (?, ?, ?, ?, ?)
    """, (timestamp, code_hygiene, architectural_depth, security_posture, employability_delta))
    conn.commit()
    conn.close()

def get_audit_history():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT timestamp, code_hygiene, architectural_depth, security_posture, overall_employability_delta
        FROM audit_history
        ORDER BY timestamp ASC
    """)
    rows = cursor.fetchall()
    conn.close()
    
    history = []
    for row in rows:
        history.append({
            "timestamp": row[0],
            "code_hygiene": row[1],
            "architectural_depth": row[2],
            "security_posture": row[3],
            "overall_employability_delta": row[4]
        })
    return history
