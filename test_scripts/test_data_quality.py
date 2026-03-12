import inspect
import pytest_check as check
import pandas as pd
import pytest
from decorator import append
from sqlalchemy import create_engine
import pydoc

from common_utilities.utilities import metadata_validation_tgt_tbl_existance, metadata_validation_tgt_tbl_columns, \
    metadata_validation_tgt_tbl_columns_datatype, duplicate_check_colmswise_from_file, duplicate_check_overall_file
from config.etl_configuration import SSMS_SERVER, SSMS_DATABASE, SSMS_DRIVER, SSMS_TRUSTED_CONNECTION, \
    MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST, MYSQL_PORT, MYSQL_DATABASE, SSMS_DATABASE_TGT

# ssms connection-Stagging table DB
sms_db_con_tgt = create_engine(
    f"mssql+pyodbc://@{SSMS_SERVER}/{SSMS_DATABASE_TGT}"
    f"?driver={SSMS_DRIVER.replace(' ', '+')}"
    f"&trusted_connection={SSMS_TRUSTED_CONNECTION}"
)


# mysql connection - Source table DB
mysql_engine = create_engine(
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}")

# logging configuration
import logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
file_handler = logging.FileHandler(
    r"C:\Users\Admin\PycharmProjects\capstone_etlqalabs_2025_test_automation_framework\log\file_col_dup_check.log",
mode='a',
    encoding='utf-8')
logger.addHandler(file_handler)

class TestDataQuality():
    #Duplicate checks in columns of each source file
    @pytest.mark.skip
    def test_duplicate_check_in_files_columns_sales_data(self):
        logger.info(f"Columnwise Duplicate validation for files started...!!!! ")
        dup_col=[]
        for col in ['sales_id','product_id','store_id','quantity','price','sale_date','region']:
            try:
                tc_nm=inspect.currentframe().f_code.co_name
                dup_ststus=duplicate_check_colmswise_from_file(r'test_data\sales_data.csv', '.csv', col)

                if dup_ststus==False:
                    logger.error(f"There are duplicate record in the file in column {col} ")
                    dup_col.append(col)
                else:
                    logger.info(f"Duplicate check is pass for column {col} ")
            except Exception as e:
                logger.error(f"Error occurer during Columnwise Duplicate validation check : {e}")
        logger.info("Columnwise Duplicate validation check Completed....!!!")
        if len(dup_col)>0:
            pytest.fail(f"Test case fail due to there are dupplicate records column {dup_col}")

    @pytest.mark.skip
    def test_duplicate_check_in_files_columns_product_data(self):
        logger.info(f"Columnwise Duplicate validation for files started...!!!! ")
        dup_col = []
        for col in ['product_id','product_name','category','price','stock_quantity','brand','rating']:
            try:
                tc_nm = inspect.currentframe().f_code.co_name
                dup_ststus = duplicate_check_colmswise_from_file(r'test_data\product_data.csv', '.csv', col)
                if dup_ststus == False:
                    logger.error(f"There are duplicate record in the file in column {col} ")
                    dup_col.append(col)
                else:
                    logger.info(f"Duplicate check is pass for column {col} ")
            except Exception as e:
                logger.error(f"Error occurer during Columnwise Duplicate validation check : {e}")
        logger.info("Columnwise Duplicate validation check Completed....!!!")
        if len(dup_col) > 0:
            pytest.fail(f"Test case fail due to there are dupplicate records column {dup_col}")



    @pytest.mark.skip
    def test_duplicate_check_in_files_columns_inventry_data(self):
        logger.info(f"Columnwise Duplicate validation for files started...!!!! ")
        dup_col = []
        for col in ['product_id', 'store_id', 'quantity_on_hand', 'last_updated']:
            try:
                tc_nm = inspect.currentframe().f_code.co_name
                dup_ststus = duplicate_check_colmswise_from_file(r'test_data\inventry_data.xml', '.xml', col)
                if dup_ststus == False:
                    logger.error(f"There are duplicate record in the file in column {col} ")
                    dup_col.append(col)
                else:
                    logger.info(f"Duplicate check is pass for column {col} ")
            except Exception as e:
                logger.error(f"Error occurer during Columnwise Duplicate validation check : {e}")
        logger.info("Columnwise Duplicate validation check Completed....!!!")
        if len(dup_col) > 0:
            pytest.fail(f"Test case fail due to there are dupplicate records column {dup_col}")


    @pytest.mark.skip
    def test_duplicate_check_in_files_columns_supplier_data(self):
        logger.info(f"Columnwise Duplicate validation for files started...!!!! ")
        dup_col = []
        for col in ['supplier_id', 'supplier_name', 'contact_name', 'contact_email', 'contact_phone', 'country', 'rating', 'last_order_date']:
            try:
                tc_nm = inspect.currentframe().f_code.co_name
                dup_ststus = duplicate_check_colmswise_from_file(r'test_data\supplier_data.json', '.json', col)
                if dup_ststus == False:
                    logger.error(f"There are duplicate record in the file in column {col} ")
                    dup_col.append(col)
                else:
                    logger.info(f"Duplicate check is pass for column {col} ")
            except Exception as e:
                logger.error(f"Error occurer during Columnwise Duplicate validation check : {e}")
        logger.info("Columnwise Duplicate validation check Completed....!!!")
        if len(dup_col) > 0:
            pytest.fail(f"Test case fail due to there are dupplicate records column {dup_col}")

    # Duplicate checks in each source file
    @pytest.mark.skip
    def test_duplicate_check_in_sales_data_files(self):
        logger.info(f"Duplicate validation for files started...!!!! ")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            dup_status = duplicate_check_overall_file(r'test_data/sales_data.csv', '.csv')
            if dup_status == True:
                logger.error(f"There are duplicate record in the file ")
            else:
                logger.info(f"There are no duplicate in file hence check is pass for file  ")

        except Exception as e:
            logger.error(f"Error occurer during Columnwise Duplicate validation check : {e}")

        logger.info("Duplicate validation check for file Completed....!!!")

        if dup_status:
            pytest.fail(f"{tc_nm} fail due to there are dupplicate records in file..")

    @pytest.mark.skip
    def test_duplicate_check_in_product_data_files(self):
        logger.info(f"Duplicate validation for files started...!!!! ")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            dup_status = duplicate_check_overall_file(r'test_data/product_data.csv', '.csv')
            if dup_status == True:
                logger.error(f"There are duplicate record in the file ")
            else:
                logger.info(f"There are no duplicate in file hence check is pass for file  ")

        except Exception as e:
            logger.error(f"Error occurer during Columnwise Duplicate validation check : {e}")

        logger.info("Duplicate validation check for file Completed....!!!")

        if dup_status:
            pytest.fail(f"{tc_nm} fail due to there are dupplicate records in file..")




    @pytest.mark.skip
    def test_duplicate_check_in_supplier_data_files(self):
        logger.info(f"Duplicate validation for files started...!!!! ")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            dup_status = duplicate_check_overall_file(r'test_data/supplier_data.json', '.json')
            if dup_status == True:
                logger.error(f"There are duplicate record in the file ")
            else:
                logger.info(f"There are no duplicate in file hence check is pass for file  ")

        except Exception as e:
            logger.error(f"Error occurer during Columnwise Duplicate validation check : {e}")

        logger.info("Duplicate validation check for file Completed....!!!")

        if dup_status:
            pytest.fail(f"{tc_nm} fail due to there are dupplicate records in file..")

    @pytest.mark.skip
    def test_duplicate_check_in_inventry_data_files(self):
        logger.info(f"Duplicate validation for files started...!!!! ")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            dup_status = duplicate_check_overall_file(r'test_data/inventry_data.xml', '.xml')
            if dup_status == True:
                logger.error(f"There are duplicate record in the file ")
            else:
                logger.info(f"There are no duplicate in file hence check is pass for file  ")

        except Exception as e:
            logger.error(f"Error occurer during Columnwise Duplicate validation check : {e}")

        logger.info("Duplicate validation check for file Completed....!!!")

        if dup_status:
            pytest.fail(f"{tc_nm} fail due to there are dupplicate records in file..")