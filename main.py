import psycopg2
connection = psycopg2.connect(
    database="crm_db"
)

# clolse connection
connection.close()
