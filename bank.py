def transfer(db, sender, receiver, amount):
    if sender.balance < amount:
        raise ValueError("Not enough money")
    sender.balance -= amount
    receiver.balance += amount
    db.commit()


def find_user(cursor, name):
    cursor.execute(f"SELECT * FROM users WHERE name = '{name}'")
    return cursor.fetchone()


def refund(db, payment, amount):
    if amount > payment.total:
        raise ValueError("Too much")
    payment.refunded += amount
    db.commit()
