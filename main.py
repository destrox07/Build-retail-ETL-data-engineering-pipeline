from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data
from src.logger import logger


def run_pipeline():
    try:
        logger.info("ETL PIPELINE STARTED")

        # STEP 1: Extract
        logger.info("Starting data extraction")
        raw_data = extract_data()

        # STEP 2: Transform
        logger.info("Starting data transformation")
        clean_data = transform_data(raw_data)

        # STEP 3: Load
        logger.info("Starting database loading")
        load_data(clean_data)

        logger.info(
            "ETL PIPELINE COMPLETED. Records loaded: %s",
            len(clean_data)
        )

        print("\nETL PIPELINE COMPLETED SUCCESSFULLY")

    except Exception:
        logger.exception("ETL PIPELINE FAILED")
        raise


if __name__ == "__main__":
    run_pipeline()
