
import logging

from extractor import extract_books
from transformer import transform_books
from loader import load_books
from notifier import send_email_report


logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def run_pipeline():

    logger.info("Pipeline started")

    try:
        extraction_result = extract_books()

        books = extraction_result["books"]
        failed_pages = extraction_result["failed_pages"]

        logger.info("Extraction completed: %s books collected", len(books))

        cleaned_data = transform_books(books)

        logger.info("Transformation completed: %s records cleaned", len(cleaned_data))

        loaded_count = load_books(cleaned_data)

        logger.info("Database loading completed: %s records processed", loaded_count)

        if failed_pages:
            status = "PARTIAL"
            logger.warning("Some pages failed: %s", failed_pages)
        else:
            status = "SUCCESS"

        summary = {
            "status": status,
            "extracted_count": len(books),
            "cleaned_count": len(cleaned_data),
            "loaded_count": loaded_count
        }

        print("\n--- PIPELINE SUMMARY ---")
        print("Pipeline status:", status)
        print("Books extracted:", len(books))
        print("Books cleaned:", len(cleaned_data))
        print("Books processed by loader:", loaded_count)
        print("Failed pages:", failed_pages)

        send_email_report(summary)

        logger.info("Pipeline completed with status: %s", status)

    except Exception:
        logger.exception("Pipeline failed")
        raise


if __name__ == "__main__":
    run_pipeline()
