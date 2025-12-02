import psycopg2

def get_connection():
    return psycopg2.connection(
        database="crm_db"
    )

