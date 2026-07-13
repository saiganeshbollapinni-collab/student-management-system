import mysql.connector

def db_connect():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            port=3306,
            password='root'
        )
        if connection.is_connected():
            query = """create database if not exists student"""
            cursor = connection.cursor()
            cursor.execute(query)
            cursor.execute("use student")
            print('db_connected')
            return connection
    except Exception as e:
        print(f"error occured while connecting db: {e}")

def execute_query(connection, query, data=None):
    try:
        cursor = connection.cursor()
        if data:
            cursor.execute(query, data)
        else:
            cursor.execute(query)
        connection.commit()
        print("Query executed successfully")
    except Exception as e:
        print(f"Error occurred:{e} with data:{data} query:{query}")

def create_table(conn):
    query = """create table if not exists student(
        id int primary key auto_increment,
        name varchar(50),
        phone varchar(12),
        address varchar(125),
        class_name varchar(50)
    )"""
    execute_query(conn, query)

def insert_student(conn, name, phone, address, class_name):
    query = """insert into student(name, phone, address, class_name) values(%s, %s, %s, %s)"""
    data = (name, phone, address, class_name)
    execute_query(conn, query, data)

def fetch_all(connection):
    query = "select * from student"
    cursor = connection.cursor()
    cursor.execute(query)
    return cursor.fetchall()   # fixed: fetchall() is a method call on cursor

def main():
    connection = db_connect()
    create_table(connection)
    #insert_student(connection, "Ram", "1234567890", "Ayodhya", "python")
    students = fetch_all(connection)
    print(students)   # so you actually see the results

main()

