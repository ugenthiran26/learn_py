import pymysql

connection = pymysql.connect(
    host='localhost',
    user='root',
    password='',
    database='test_db',
    cursorclass=pymysql.cursors.DictCursor
);
try:

    with connection.cursor() as cursor:
        create_query = """create table if not exists employees(
            id int auto_increment primary key,
            name varchar(50) not null,
            age int not null
        );"""
        cursor.execute(create_query)

        insert_query = """insert into employees(name,age) values(%s, %s)"""
        values = [('ram', 22), ('sam', 23), ('dan', 24)]
        cursor.executemany(insert_query, values)
        connection.commit()

        select_query = """select * from employees"""
        cursor.execute(select_query)
        result=cursor.fetchall()
    with open('employees.txt', 'w') as f:
        for row in result:
            f.write(f"{row}\n")

finally:
    print("Execution completed")