import sqlite3


LOG_COLUMNS = {
    "department": "TEXT DEFAULT 'Security'",
    "channel": "TEXT DEFAULT 'endpoint'",
    "policy": "TEXT DEFAULT 'General Monitoring'",
    "action": "TEXT DEFAULT 'Allowed'",
    "severity_score": "INTEGER DEFAULT 25",
    "size_kb": "INTEGER DEFAULT 0",
}


def _get_columns(cursor):
    cursor.execute("PRAGMA table_info(logs)")
    return {row[1] for row in cursor.fetchall()}


def init_db():
    conn = sqlite3.connect("dlp.db")
    c = conn.cursor()

    c.execute('''
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        classification TEXT,
        risk TEXT,
        source TEXT,
        user TEXT,
        department TEXT DEFAULT 'Security',
        channel TEXT DEFAULT 'endpoint',
        policy TEXT DEFAULT 'General Monitoring',
        action TEXT DEFAULT 'Allowed',
        severity_score INTEGER DEFAULT 25,
        size_kb INTEGER DEFAULT 0,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    ''')

    existing_columns = _get_columns(c)
    for column_name, column_type in LOG_COLUMNS.items():
        if column_name not in existing_columns:
            c.execute(f"ALTER TABLE logs ADD COLUMN {column_name} {column_type}")

    conn.commit()
    conn.close()


def insert_log(
    filename,
    classification,
    risk,
    source,
    user,
    department="Security",
    channel="endpoint",
    policy="General Monitoring",
    action="Allowed",
    severity_score=25,
    size_kb=0,
):
    conn = sqlite3.connect("dlp.db")
    c = conn.cursor()

    c.execute('''
    INSERT INTO logs (
        filename,
        classification,
        risk,
        source,
        user,
        department,
        channel,
        policy,
        action,
        severity_score,
        size_kb
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        filename,
        classification,
        risk,
        source,
        user,
        department,
        channel,
        policy,
        action,
        severity_score,
        size_kb,
    ))

    conn.commit()
    conn.close()
