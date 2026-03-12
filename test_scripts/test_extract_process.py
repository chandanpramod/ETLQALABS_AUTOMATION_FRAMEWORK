import inspect
import pandas as pd
import pytest
from sqlalchemy import create_engine
from common_utilities.utilities import validation_expected_vs_actual_extraction_process_file_to_table, \
    validation_expected_vs_actual_table_to_table, validation_expected_vs_actual_extraction_process_table_to_tabe
from config.etl_configuration import SSMS_SERVER, SSMS_DATABASE, SSMS_DRIVER, SSMS_TRUSTED_CONNECTION, MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST, MYSQL_PORT, MYSQL_DATABASE
# """
# # ssms connection-Statting table DB
# sms_db_con = create_engine(
#                 f"mssql+pyodbc://@{SSMS_SERVER}/{SSMS_DATABASE}"
#                 f"?driver={SSMS_DRIVER.replace(' ', '+')}"
#                 f"&trusted_connection={SSMS_TRUSTED_CONNECTION}"
#             )
#
# # mysql connection - Source table DB
# mysql_engine = create_engine(f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}")
# """
# logging configuration
import logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(
    r"C:\Users\Admin\PycharmProjects\capstone_etlqalabs_2025_test_automation_framework\log\extractvalidation.log",
    mode='a',
    encoding='utf-8'
)

formatter = logging.Formatter('%(asctime)s-%(levelname)s-%(message)s')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

class TestDataExtractValidations:

#File to Database validation way  : file to table validation

#File to table validaton
    @pytest.mark.skip
    def test_sales_file_vs_stg_sales_tbl(self,connect_to_ssms_db):
        logger.info("Data validation for Sales data started....!!!")
        try:
            tc_nm= inspect.currentframe().f_code.co_name
            tgt_query="select * from [stagging_db].[dbo].[sgt_sales]; "
            validation_expected_vs_actual_extraction_process_file_to_table(r"test_data\sales_data.csv",
                                                             '.csv',connect_to_ssms_db,tgt_query,tc_nm)
        except Exception as e:
            logger.error(f"Error occure during sales data extraction process from source :{e} ")

        logger.info("Data validation for Sales data completed....!!!")

    @pytest.mark.skip
    def test_product_file_vs_stg_product_tbl(self,connect_to_ssms_db):
        logger.info("Data validation for Product data started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            tgt_query = "select * from [stagging_db].[dbo].[sgt_product]; "
            validation_expected_vs_actual_extraction_process_file_to_table(r"test_data\product_data.csv",'.csv', connect_to_ssms_db, tgt_query,tc_nm)
        except Exception as e:
            logger.error(f"Error occure during data extraction process from source : {e}")

        logger.info("Data validation for Product data completed....!!!")




    @pytest.mark.skip
    def test_invenry_file_vs_stg_inventry_tbl(self,connect_to_ssms_db):
        logger.info("Data validation for Inventry data started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            tgt_query = "select * from [stagging_db].[dbo].[sgt_inventry]; "
            validation_expected_vs_actual_extraction_process_file_to_table(r"test_data\inventry_data.xml",
                                                             '.xml', connect_to_ssms_db, tgt_query,tc_nm)
        except Exception as e:
            logger.error(f"Error occure during Inventry data extraction process from source : {e}")

        logger.info("Data validation for Inventry data completed....!!!")



    @pytest.mark.skip
    def test_supplier_file_vs_stg_supplier_tbl(self,connect_to_ssms_db):
        logger.info("Data validation for Supplier data started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            tgt_query = "select * from [stagging_db].[dbo].[sgt_supplier]; "
            validation_expected_vs_actual_extraction_process_file_to_table(r"test_data\supplier_data.json",
                                                             '.json', connect_to_ssms_db,tgt_query,tc_nm)
        except Exception as e:
            logger.error(f"Error occure during Supplier data extraction process from source : {e}")

        logger.info("Data validation for Supplier data completed....!!!")


    # @pytest.mark.skip
    # def test_store_mysql_vs_stg_supplier_tbl(self):
    #     logger.info("Data validation for store data started....!!!")
    #     try:
    #         sourece_query="select * from stores;"
    #         df_expected_store_data=pd.read_sql(sourece_query,mysql_engine)
    #         stagging_qyery="select * from [stagging_db].[dbo].[sgt_stores];"
    #         df_actual_store=pd.read_sql(stagging_qyery,sms_db_con)
    #         assert df_expected_store_data.equals(df_actual_store),"Store Data matches"
    #     except Exception as e:
    #         logger.error(f"Error occure during stre data extraction process from source : {e}")
    #
    #     logger.info("Data validation for store data completed....!!!")


#Database to Database validation way 1 : table to table validation
    @pytest.mark.skip
    def test_src_store_tbl_vs_stg_store_tbl(self,connect_to_mysql_db,connect_to_ssms_db):
        logger.info("Data validation for Store table data started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            validation_expected_vs_actual_extraction_process_table_to_tabe(connect_to_mysql_db,connect_to_ssms_db, "test_db.stores","[stagging_db].[dbo].[sgt_stores]", tc_nm)
        except Exception as e:
            logger.error(f"Error occure during Store data extraction process from table : {e}")
        logger.info("Data validation for Store data completed....!!!")


