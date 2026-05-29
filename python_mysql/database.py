from mysql.connector import connect

config = {
    'user': 'root',
    'password': '12345',
    'host': 'localhost',
    'database': 'acme'
}

db = connect(**config)

cursor = db.cursor()