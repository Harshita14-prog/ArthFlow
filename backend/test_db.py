from app.database import engine

try:
    with engine.connect() as connection:
        print("Successfully connected to ArthFlow MySQL database!")
except Exception as e:
    print("Database connection failed!")
    print(e)