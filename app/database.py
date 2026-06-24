from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from .config import settings
# from sqlalchemy.ext.declarative import declarative_base

# SQLALCHEMY_DATABASE_URL = 'postgresql+psycopg://postgres:root@localhost/orm'
SQLALCHEMY_DATABASE_URL = f'postgresql+psycopg://{settings.DATABASE_USERNAME}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOSTNAME}:{settings.DATABASE_PORT}/{settings.DATABASE_NAME}'


engine = create_engine(SQLALCHEMY_DATABASE_URL,echo=False)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# import psycopg
# from psycopg.rows import dict_row
# import time
# while True:
#     try:
#         conn = psycopg.connect(host='localhost', dbname='fastapi', user='postgres', password='root', row_factory=dict_row)
#         with conn.cursor() as cur:
#             print('Database Connection was succesfull!')
#             # cur.execute("""SELECT * FROM posts""")
#             # posts = cur.fetchall()  
#             # print(posts)
#             break
#     except Exception as e:
#         print("Connecting to Database failed")
#         print('ERROR: ', e)
#         time.sleep(2)