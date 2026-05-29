from database import cursor, db


def add_log(text, user):
    sql = ("INSERT INTO logs(text, user) VALUES(%s, %s)")
    cursor.execute(sql, (text, user,))
    db.commit()
    log_id = cursor.lastrowid
    print('Added log {}'.format(log_id))
    
    
# add_log('THis is log one', 'Brad')
# add_log('THis is log two', 'Jeff')
# add_log('THis is log three', 'Jane')


# get logs
def get_logs():
    sql = (" SELECT * FROM logs ORDER BY created DESC")
    cursor.execute(sql)
    result = cursor.fetchall()
    
    for row in result:
        print(row)


def get_log(id):
    sql = (" SELECT * FROM logs WHERE id = %s")
    cursor.execute(sql, (id,))
    result = cursor.fetchone()
    
    for row in result:
        print(row)

def update_log(id, text):
    sql = ('UPDATE logs SET text = %s WHERE id = %s')
    cursor.execute(sql, (text, id,))
    db.commit()
    print('Updated log {}'.format(id))


def delete_log(id, text):
    sql = ('DELETE FROM logs WHERE id = %s')
    cursor.execute(sql, (text, id,))
    db.commit()
    print("Log removed")

    
    


get_logs()
get_log(2)
update_log(2, 'This is the updated log two')
get_log(2)