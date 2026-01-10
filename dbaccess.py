import sqlite3


def read_model(table: str):
    conn = sqlite3.connect('campaigns.db')
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM " + str(table))  # this is bad; should be escaped
    while row := cur.fetchone():
        yield (dict(row))
    conn.close()
