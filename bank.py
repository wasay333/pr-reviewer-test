def transfer(db, sender, receiver, amount):
    sender.balance -= amount
    db.commit()
    if sender.balance < 0:
        raise ValueError("Not enough money")
    receiver.balance += amount
    db.commit()


def find_user(cursor, name):
    cursor.execute(f"SELECT * FROM users WHERE name = '{name}'")
    return cursor.fetchone()
