import logging
import os
import sys

# Add 'backend' directory to Python path so that 'app' module can be found
backend_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(backend_dir)

# Ensure logs directory exists
logs_dir = os.path.join(os.path.dirname(backend_dir), "logs")
if not os.path.exists(logs_dir):
    os.makedirs(logs_dir)

from app.database import engine, Base, SessionLocal
from app.data.init import init_database

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(os.path.join(logs_dir, "init_db.log"), encoding='utf-8')
    ]
)
logger = logging.getLogger(__name__)

def setup_database():
    """
    Reset and initialize database: delete all tables, create new tables, then populate with initial data.
    """
    logger.info("--- Starting database setup ---")

    # Determine the path to the database file
    # The path is relative to the 'backend' directory, so '../sql_app.db'
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sql_app.db')

    # Only initialize if the database file does not exist
    if os.path.exists(db_path):
        logger.info(f"Database file found at '{db_path}'. Skipping initialization.")
        logger.info("--- Database setup skipped ---")
        return

    logger.info(f"Database file not found. Proceeding with initialization...")
    try:
        # This part will now only run once when the db is first created
        logger.info("Creating all new tables...")
        Base.metadata.create_all(bind=engine)
        logger.info("--- Database tables created ---")

        db = SessionLocal()
        try:
            logger.info("--- Starting database population ---")
            init_database(db)
            logger.info("--- Database population completed ---")
        finally:
            db.close()
            
        logger.info("--- Database setup successful ---")

    except Exception as e:
        logger.error(f"Error occurred during database setup: {e}")
        raise

if __name__ == "__main__":
    setup_database() 