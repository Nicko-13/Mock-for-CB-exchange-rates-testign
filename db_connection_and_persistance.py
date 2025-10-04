import time
import threading

import psycopg2

conn1 = psycopg2.connect(
    dbname="postgres_db",
    user="postgres_user",
    password="postgres_password",
    host="localhost",
    port="5433",
)

conn2 = psycopg2.connect(
    dbname="postgres_db",
    user="postgres_user",
    password="postgres_password",
    host="localhost",
    port="5433",
)

cur1 = conn1.cursor()
cur2 = conn2.cursor()


def create_table(conn):
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS employees_and_managers;")

    cur.execute(
        """
        create table if not exists employees_and_managers(
            id int primary key,
            name varchar(255) not null,
            manager_id int
        );
        """
    )

    cur.execute(
        """
        insert into employees_and_managers values
            (1, 'Employer1', null),
            (2, 'Employer2', 1),
            (3, 'Employer3', 1),
            (4, 'Employer4', 2),
            (5, 'Employer5', 3);
        """
    )
    conn.commit()


def initiate_update(cur, value: int, connection_num: int):
    print(f'start connection {connection_num}')
    cur.execute(f'update employees_and_managers set manager_id = {value} where id = 1;')


def select_blocked_row(cur, connection_num: int):
    print(f'trying to select within connection {connection_num}')
    cur.execute('select * from employees_and_managers where id = 1 for update;')
    cur.execute('commit;')
    print(f'...and it works with connection {connection_num}!')


def emulate_different_transactions():
    initiate_update_first_connection = threading.Thread(
        target=initiate_update, args=(cur1, 8, 1)
    )
    select_row_first_connection = threading.Thread(
        target=select_blocked_row, args=(cur1, 1)
    )
    select_row_second_connection = threading.Thread(
        target=select_blocked_row, args=(cur2, 2)
    )

    initiate_update_first_connection.start()
    time.sleep(3)
    select_row_second_connection.start()
    time.sleep(3)
    select_row_first_connection.start()


if __name__ == '__main__':
    emulate_different_transactions()
