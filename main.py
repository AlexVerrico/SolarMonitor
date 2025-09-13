import os.path
import subprocess
import json
import sqlite3
import datetime

import config
from monitored_fields import monitored_fields

db_file = config.SQLITE_DB_PATH

if not os.path.exists(db_file):
    with sqlite3.connect(db_file) as conn:
        cursor = conn.cursor()
        cursor.execute('CREATE TABLE main.db_version (version INTEGER);')
        cursor.execute('INSERT INTO main.db_version VALUES (1);')
        conn.commit()

with sqlite3.connect(db_file) as conn:
    cursor = conn.cursor()
    cursor.execute('SELECT version FROM main.db_version;')
    version = cursor.fetchone()[0]
    if version < 2:
        cursor.execute('CREATE TABLE main.inverter_records (timestamp INTEGER, data_type STRING, data_value STRING);')
        cursor.execute('UPDATE main.db_version SET version = 2;')
        conn.commit()


x = subprocess.run([config.MPP_SOLAR_BINARY_PATH, "-p", config.MPP_SOLAR_DEVICE, "--getstatus", "-o", "json"], capture_output=True)
print('x')
stdout_raw = x.stdout
print(stdout_raw)

parsed = json.loads(stdout_raw)
timestamp = int(datetime.datetime.utcnow().timestamp())
with sqlite3.connect(db_file) as conn:
    cursor = conn.cursor()
    for field in monitored_fields.values():
        cursor.execute(f"""INSERT INTO main.inverter_records VALUES ({timestamp}, '{field["name"]}', '{parsed[field["name"]]}');""")
    conn.commit()
