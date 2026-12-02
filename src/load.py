import os
from sqlalchemy import create_engine
from dotenv import load_dotenv


def load_data(df):

    print("\nSTARTING DATA LOADING")

    load_dotenv()

    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD")
    db_host = os.getenv("DB_HOST")
    db_port = os.getenv("DB_PORT")
    db_name = os.getenv("DB_NAME")

    connection_string = (
        f"postgresql+psycopg2://{db_user}:{db_password}"
        f"@{db_host}:{db_port}/{db_name}"
    )

    engine = create_engine(connection_string)

    try:
        df.to_sql(
            name="sales",
            con=engine,
            if_exists="replace",
            index=False
        )

        print("DATA LOADED SUCCESSFULLY")
        print("Rows loaded:", len(df))

    finally:
        engine.dispose()