import inspect
import pandas as pd
import pytest
from sqlalchemy import create_engine
from common_utilities.utilities import validation_expected_vs_actual_extraction_process_file_to_table, \
    validation_expected_vs_actual_table_to_table, validation_expected_vs_actual_extraction_process_table_to_tabe, \
    validation_monthly_sales_summary_expected_vs_actual_table_to_table, \
    validation_fact_sale_expected_vs_actual_table_to_table, \
    validation_inventory_levels_by_store_expected_vs_actual_table_to_table
from config.etl_configuration import SSMS_SERVER, SSMS_DATABASE, SSMS_DRIVER, SSMS_TRUSTED_CONNECTION, MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST, MYSQL_PORT, MYSQL_DATABASE

# logging configuration
import logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(
    r"C:\Users\Admin\PycharmProjects\capstone_etlqalabs_2025_test_automation_framework\log\DataLoadingValidation.log",
    mode='a',
    encoding='utf-8'
)

formatter = logging.Formatter('%(asctime)s-%(levelname)s-%(message)s')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)


def validation_sales_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_tgt_db, src_query, tgt_query,
                                                       tc_nm):
    pass


class TestLoadingValidation:

    ##Database to Database validation way 2 : table to table validation
    @pytest.mark.skip
    def test_Monthly_sales_summary_to_tgt_Monthly_sales_summary(self,connect_to_ssms_db,connect_to_ssms_tgt_db):
        logger.info("Data validation for loading data to monthly_sales_summary table data started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = "select product_id,Year,Month,Total_sale from [stagging_db].[dbo].[Monthly_sale_Summary_Source] order by product_id;"
            tgt_query = "select product_id,Year,Month,Total_sales from [EDW_DB].[dbo].[monthly_sales_summary] order by product_id;"
            validation_monthly_sales_summary_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_tgt_db, src_query,tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during loading data to monthly_sales_summary table : {e}")
        logger.info("Data validation for loading data to monthly_sales_summary table completed....!!!")



    @pytest.mark.skip
    def test_salse_with_details_to_tgt_fact_sales(self,connect_to_ssms_db,connect_to_ssms_tgt_db):
        logger.info("Data validation for loading data to fact_sales table data started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = "select sales_id,product_id,store_id,quantity,sales_Amount,sale_date from [stagging_db].[dbo].[Sales_with_Details] order by sales_id,product_id,store_id,quantity,sales_Amount,sale_date;"
            tgt_query = "select sales_id,product_id,store_id,quantity,total_sales ,sale_date from [EDW_DB].[dbo].[fact_sales] order by sales_id,product_id,store_id,quantity,total_sales ,sale_date;"
            validation_fact_sale_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_tgt_db, src_query,tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during loading data to fact_sales table : {e}")
        logger.info("Data validation for loading data to fact_sales table completed....!!!")

    @pytest.mark.skip
    def test_sgt_inventry_to_fact_inventory(self, connect_to_ssms_db, connect_to_ssms_tgt_db):
        logger.info("Data validation for loading data to fact_inventory table data started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = "select product_id,store_id,quantity_on_hand,last_updated from [stagging_db].[dbo].[sgt_inventry] order by product_id,store_id,quantity_on_hand,last_updated;"
            tgt_query = "SELECT product_id,store_id,quantity_on_hand,last_updated FROM [EDW_DB].[dbo].[fact_inventory] order by product_id,store_id,quantity_on_hand,last_updated;"
            validation_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_tgt_db, src_query,
                                                             tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during loading data to fact_inventory table : {e}")
        logger.info("Data validation for loading data to fact_inventory table completed....!!!")

    @pytest.mark.skip
    def test_inventry_level_to_tgt_inventory_levels_by_store(self,connect_to_ssms_db,connect_to_ssms_tgt_db):
        logger.info("Data validation for loading data to inventory_levels_by_store table data started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = "select store_id,Total_Inventry from [stagging_db].[dbo].[inventry_level] order by store_id,Total_Inventry ;"
            tgt_query = "select store_id,total_inventory from [EDW_DB].[dbo].[inventory_levels_by_store] order by store_id,total_inventory;"
            validation_inventory_levels_by_store_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_tgt_db, src_query,tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during loading data to inventory_levels_by_store table : {e}")
        logger.info("Data validation for loading data to inventory_levels_by_store table completed....!!!")




