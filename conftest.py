import pandas as pd
import pytest
from sqlalchemy import create_engine
import pydoc

from config.etl_configuration import SSMS_SERVER, SSMS_DATABASE, SSMS_DRIVER, SSMS_TRUSTED_CONNECTION, \
    MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST, MYSQL_PORT, MYSQL_DATABASE, SSMS_DATABASE_TGT

# ssms connection-Stagging table DB
sms_db_con = create_engine(
    f"mssql+pyodbc://@{SSMS_SERVER}/{SSMS_DATABASE}"
    f"?driver={SSMS_DRIVER.replace(' ', '+')}"
    f"&trusted_connection={SSMS_TRUSTED_CONNECTION}"
)

#
# print(connection_string)


# mysql connection - Source table DB
mysql_engine = create_engine(
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}")

# logging configuration
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
file_handler = logging.FileHandler(
    r"C:\Users\Admin\PycharmProjects\capstone_etlqalabs_2025_test_automation_framework\log\conf_test.log",
mode='a',
    encoding='utf-8')
logger.addHandler(file_handler)

@pytest.fixture()
def connect_to_ssms_db():
    logger.info("SSMS Database connection in progress.....!!!!")
    sms_db_con = create_engine(
        f"mssql+pyodbc://@{SSMS_SERVER}/{SSMS_DATABASE}"
        f"?driver={SSMS_DRIVER.replace(' ', '+')}"
        f"&trusted_connection={SSMS_TRUSTED_CONNECTION}"
    ).connect()
    logger.info("SSMS Database connection established successfully .....!!!!")
    yield sms_db_con
    sms_db_con.close()
    logger.info("SSMS Database connection closed successfully .....!!!!")

@pytest.fixture()
def connect_to_mysql_db():
    logger.info("My SQL Database connection in progress.....!!!!")
    mysql_engine = create_engine(
        f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}").connect()

    logger.info("My SQL Database connection established successfully .....!!!!")
    yield sms_db_con
    mysql_engine.close()
    logger.info("My SQL Database connection closed successfully .....!!!!")

@pytest.fixture()
def connect_to_ssms_tgt_db():
    logger.info("SSMS_TGT Database connection in progress.....!!!!")
    sms_db_con = create_engine(
        f"mssql+pyodbc://@{SSMS_SERVER}/{SSMS_DATABASE_TGT}"
        f"?driver={SSMS_DRIVER.replace(' ', '+')}"
        f"&trusted_connection={SSMS_TRUSTED_CONNECTION}"
    ).connect()
    logger.info("SSMS_TGT Database connection established successfully .....!!!!")
    yield sms_db_con
    sms_db_con.close()
    logger.info("SSMS_TGT Database connection closed successfully .....!!!!")