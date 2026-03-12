import inspect

import pandas as pd
import pytest
from sqlalchemy import create_engine
import pydoc

from common_utilities.utilities import metadata_validation_tgt_tbl_existance, metadata_validation_tgt_tbl_columns, \
    metadata_validation_tgt_tbl_columns_datatype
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
    r"C:\Users\Admin\PycharmProjects\capstone_etlqalabs_2025_test_automation_framework\log\metadata_validation.log",
mode='a',
    encoding='utf-8')
logger.addHandler(file_handler)

class TestMetadataValidaion():
    #Metadata testing- Existance of target table
    @pytest.mark.skip
    def test_metadata_tgt_tbl_exist(self,connect_to_ssms_tgt_db):
        expected_tbl_list = ['fact_sales', 'fact_inventory', 'inventory_levels_by_store', 'monthly_sales_summary']
        logger.info(f"Metadata validation for target table existance started for expected list is : {expected_tbl_list}")

        try:
            missing_tbl_list= metadata_validation_tgt_tbl_existance(sms_db_con_tgt,expected_tbl_list)
            assert len(missing_tbl_list)==0,f"There is missing target table are : {missing_tbl_list}"
        except Exception as e:
            logger.error(f"Error occure during metadata validaton target table existance : {e}")
            pytest.fail(f"Test case fail due to there is missing target tables")
        logger.info("Metadata validation for target table existance Completed....!!!")

# Metadata testing- colums names of target table
    @pytest.mark.skip
    def test_metadata_fact_sales_col_name_match_with_src(self, connect_to_ssms_tgt_db):

        expected_col_list = ['sales_id','product_id','store_id','quantity','total_sales','sale_date']
        logger.info(f"Metadata validation for fact_sales target tables Expected column names are : {expected_col_list}")

        try:
            missing_col_list = metadata_validation_tgt_tbl_columns(connect_to_ssms_tgt_db,expected_col_list,'EDW_DB','fact_sales')
            assert len(missing_col_list) == 0, f"There is missing columns are : {missing_col_list}"
        except Exception as e:
            logger.error(f"Error occure during metadata columns validaton fact_sales target table: : {e}")
            pytest.fail(f"Test case fail due to there is missing columns in fact_sales target table")
        logger.info("Metadata validation for fact_sales target table column validation Completed....!!!")


# Below method will be used if all col are fetched from src to tgt one to one mapping
#     @pytest.mark.skip
#     def test_metadata_fact_sales_col_name_match_with_src(self, connect_to_ssms_tgt_db,connect_to_ssms_db):
#         logger.info(f"Metadata validation for target tables Expected column names are :" )
#         logger.info(f"Metadata validation for source tables actual column names are : ")
#
#
#         try:
#             missing_col_list = metadata_validation_tgt_tbl_columns('EDW_DB','fact_sales',connect_to_ssms_tgt_db, 'stagging_db', 'Sales_with_Details', connect_to_ssms_db)
#             assert len(missing_col_list) == 0, f"There is missing columns are : {missing_col_list}"
#         except Exception as e:
#             logger.error(f"Error occure during metadata columns validaton target table: : {e}")
#             pytest.fail(f"Test case fail due to there is missing columns in target table")
#         logger.info("Metadata validation for target table column validation Completed....!!!")

    @pytest.mark.skip
    def test_metadata_fact_inventory_col_name_match_with_src(self, connect_to_ssms_tgt_db):
        expected_col_list = ['product_id','store_id','quantity_on_hand','last_updated']
        logger.info(f"Metadata validation for fact_inventory target tables Expected column names are : {expected_col_list}")

        try:
            missing_col_list = metadata_validation_tgt_tbl_columns(connect_to_ssms_tgt_db,expected_col_list,'EDW_DB','fact_inventory')
            assert len(missing_col_list) == 0, f"There is missing columns are : {missing_col_list}"
        except Exception as e:
            logger.error(f"Error occure during metadata columns validaton fact_inventory target table: : {e}")
            pytest.fail(f"Test case fail due to there is missing columns in target table")
        logger.info("Metadata validation for fact_inventory target table column validation Completed....!!!")

    @pytest.mark.skip
    def test_metadata_inventory_levels_by_store_col_name_match_with_src(self, connect_to_ssms_tgt_db):
        expected_col_list = ['store_id','total_inventory']
        logger.info(f"Metadata validation for inventory_levels_by_store target tables Expected column names are : {expected_col_list}")

        try:
            missing_col_list = metadata_validation_tgt_tbl_columns(connect_to_ssms_tgt_db,expected_col_list,'EDW_DB','inventory_levels_by_store')
            assert len(missing_col_list) == 0, f"There is missing columns are : {missing_col_list}"
        except Exception as e:
            logger.error(f"Error occure during metadata columns validaton inventory_levels_by_store target table: : {e}")
            pytest.fail(f"Test case fail due to there is missing columns in target table")
        logger.info("Metadata validation for inventory_levels_by_store target table column validation Completed....!!!")

    @pytest.mark.skip
    def test_metadata_monthly_sales_summary_col_name_match_with_src(self, connect_to_ssms_tgt_db):
        expected_col_list = ['product_id','month','year','total_sales']
        logger.info(f"Metadata validation for inventory_levels_by_store target tables Expected column names are : {expected_col_list}")

        try:
            missing_col_list = metadata_validation_tgt_tbl_columns(connect_to_ssms_tgt_db,expected_col_list,'EDW_DB','monthly_sales_summary')
            assert len(missing_col_list) == 0, f"There is missing columns are : {missing_col_list}"
        except Exception as e:
            logger.error(f"Error occure during metadata columns validaton inventory_levels_by_store target table: : {e}")
            pytest.fail(f"Test case fail due to there is missing columns in target table")
        logger.info("Metadata validation for inventory_levels_by_store target table column validation Completed....!!!")

 # Metadata testing- colums datatypes of target table
    @pytest.mark.skip
    def test_metadata_fact_sales_col_datatype_match_with_src(self, connect_to_ssms_tgt_db):
        expected_col_datatype_list = ['int','int','int','int','decimal','date']
        logger.info(f"Metadata validation for fact_sales target tables Expected column data types are : {expected_col_datatype_list}")

        try:
            missing_col_datatype_list = metadata_validation_tgt_tbl_columns_datatype(connect_to_ssms_tgt_db,expected_col_datatype_list,'EDW_DB','fact_sales')
            assert len(missing_col_datatype_list) == 0, f"There is missing columns datatypes are : {missing_col_datatype_list}"
        except Exception as e:
            logger.error(f"Error occure during metadata columns datatype validaton fact_sales target table: : {e}")
            pytest.fail(f"Test case fail due to there is missing columns datatypes in target table")
        logger.info("Metadata validation for fact_sales target table column datatype validation Completed....!!!")

    @pytest.mark.skip
    def test_metadata_fact_inventory_col_datatype_match_with_src(self, connect_to_ssms_tgt_db):
        expected_col_datatype_list = ['int','int','int','date']
        logger.info(f"Metadata validation for fact_inventory target tables Expected column data types are : {expected_col_datatype_list}")

        try:
            missing_col_datatype_list = metadata_validation_tgt_tbl_columns_datatype(connect_to_ssms_tgt_db,expected_col_datatype_list,'EDW_DB','fact_inventory')
            assert len(missing_col_datatype_list) == 0, f"There is missing columns datatypes are : {missing_col_datatype_list}"
        except Exception as e:
            logger.error(f"Error occure during metadata columns datatype validaton fact_inventory target table: : {e}")
            pytest.fail(f"Test case fail due to there is missing columns datatypes in target table")
        logger.info("Metadata validation for fact_inventory target table column datatype validation Completed....!!!")


    @pytest.mark.skip
    def test_metadata_inventory_levels_by_store_col_datatype_match_with_src(self, connect_to_ssms_tgt_db):
        expected_col_datatype_list = ['int','int']
        logger.info(f"Metadata validation for inventory_levels_by_store target tables Expected column data types are : {expected_col_datatype_list}")

        try:
            missing_col_datatype_list = metadata_validation_tgt_tbl_columns_datatype(connect_to_ssms_tgt_db,expected_col_datatype_list,'EDW_DB','inventory_levels_by_store')
            assert len(missing_col_datatype_list) == 0, f"There is missing columns datatypes are : {missing_col_datatype_list}"
        except Exception as e:
            logger.error(f"Error occure during metadata columns datatype validaton inventory_levels_by_store target table: : {e}")
            pytest.fail(f"Test case fail due to there is missing columns datatypes in target table")
        logger.info("Metadata validation for inventory_levels_by_store target table column datatype validation Completed....!!!")



    @pytest.mark.skip
    def test_metadata_monthly_sales_summary_col_datatype_match_with_src(self, connect_to_ssms_tgt_db):
        expected_col_datatype_list = ['int','int','int','decimal']
        logger.info(f"Metadata validation for monthly_sales_summary target tables Expected column data types are : {expected_col_datatype_list}")

        try:
            missing_col_datatype_list = metadata_validation_tgt_tbl_columns_datatype(connect_to_ssms_tgt_db,expected_col_datatype_list,'EDW_DB','monthly_sales_summary')
            assert len(missing_col_datatype_list) == 0, f"There is missing columns datatypes are : {missing_col_datatype_list}"
        except Exception as e:
            logger.error(f"Error occure during metadata columns datatype validaton monthly_sales_summary target table: : {e}")
            pytest.fail(f"Test case fail due to there is missing columns datatypes in target table")
        logger.info("Metadata validation for monthly_sales_summary target table column datatype validation Completed....!!!")


