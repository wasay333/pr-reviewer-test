def find_order(cursor, order_id):
    cursor.execute("SELECT * FROM orders WHERE id = '" + order_id + "'")
    return cursor.fetchone()
