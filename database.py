import sqlite3


conn = sqlite3.connect(

'incidents.db'

)


cursor = conn.cursor()


cursor.execute(

'''

CREATE TABLE IF NOT EXISTS incidents(

id INTEGER PRIMARY KEY,

bagid TEXT,

duration REAL,

image TEXT

)

'''

)

conn.commit()

conn.close()