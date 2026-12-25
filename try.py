import mysql.connctor

try:
    connection = mysql.connector.connect(
        host = 'localhost',
        port = 17641,
        user = ;'your_username',
        password = 'your_password',
        database = 'your_database0',
        ssl_disabled = False

    )
except mysql.connnector.Error as e:
    print(f"Error: (e)")   