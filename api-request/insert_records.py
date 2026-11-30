from api_request import fetch_data
import psycopg2
import json, uuid

def connect_to_db():
    print("connecting to PostgreSQL database....")
    try:
      conn = psycopg2.connect(
           host="postgres_warehouse",
           port=5432,
           dbname="stocks",
           user="ayoub",
           password="ayoub"
      )
      print("connected")
      return conn
    except psycopg2.Error as e:
       print(f"Db connection has failed: {e}")
       raise

CURRENCIES = {
    "usd": "US Dollar",
    "eur": "Euro",
    "gbp": "British Pound Sterling",
    "jpy": "Japanese Yen",
    "cad": "Canadian Dollar",
    "chf": "Swiss Franc",
}

def insert_records(conn, data):
    print("Inserting currency records into dev.raw_stocks_data...")
    if not isinstance(data, dict) or not isinstance(data.get("current_price"), dict):
        raise ValueError("Expected 'data' to be a dict containing a 'current_price' dict, got None or invalid payload.")
    prices = data["current_price"]
    
    try:
        with conn.cursor() as cursor:
            for code, full_name in CURRENCIES.items():
                value = prices[code]
                row_id = str(uuid.uuid4())
                raw_json = json.dumps({code: value})

                cursor.execute(
                    """
                    INSERT INTO dev.raw_stocks_data (
                        id,
                        raw_payload_json,
                        symbol,
                        full_name,
                        value
                    ) VALUES (%s, %s, %s, %s, %s)
                    """,
                    (row_id, raw_json, code.upper(), full_name, value),
                )

        conn.commit()
        print("Data successfully inserted!")
    except psycopg2.Error as e:
        conn.rollback()
        print(f"Insertion failed: {e}")
        raise    
def create_table(conn):
    print("creating table")
    try:
       cursor = conn.cursor()
       cursor.execute("""
          CREATE SCHEMA IF NOT EXISTS dev;
          CREATE TABLE IF NOT EXISTS dev.raw_stocks_data(
           id TEXT,
    	   raw_payload_json TEXT,
           symbol TEXT,
           full_name TEXT,
           value DECIMAL(18, 6),
           pulled_at TIMESTAMP default now()
          )""")
       conn.commit()
       print("Table created!")
    except psycopg2.Error as e:
        print(f"creation failed {e}")
        raise
def main():
    conn = connect_to_db()
    create_table(conn)
    #data = {'current_price': {'usd': 59331.44831840097, 'eur': 217894.74394932756, 'gbp': 94987144.97064091, 'jpy': 89139.8052793589, 'cad': 7450899.407374904, 'chf': 22407.4114291689, 'bmd': 59331.44831840097 }}
    data = fetch_data()
    insert_records(conn, data)

