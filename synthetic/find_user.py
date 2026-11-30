import sqlite3


def find_user(username: str) -> list[tuple]:
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (username TEXT)")
    connection.execute("INSERT INTO users VALUES (?)", ("mazen-demo",))

    query = "SELECT username FROM users WHERE username = ?"
    return connection.execute(query, (username,)).fetchall()
