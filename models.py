from config import cursor, db

def save_chat(prompt, response):
    sql = "INSERT INTO chats (prompt, response) VALUES (%s, %s)"
    cursor.execute(sql, (prompt, response))
    db.commit()


def get_chat_history():
    cursor.execute(
        "SELECT id, prompt, response, created_at FROM chats ORDER BY id DESC"
    )

    rows = cursor.fetchall()

    history = []

    for row in rows:
        history.append({
            "id": row[0],
            "prompt": row[1],
            "response": row[2],
            "created_at": str(row[3])
        })

    return history