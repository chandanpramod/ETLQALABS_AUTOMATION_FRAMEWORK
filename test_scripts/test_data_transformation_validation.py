import inspect
import pandas as pd
import pytest
from sqlalchemy import create_engine
from common_utilities.utilities import validation_expected_vs_actual_extraction_process_file_to_table, \
    validation_expected_vs_actual_table_to_table, validation_expected_vs_actual_extraction_process_table_to_tabe
from config.etl_configuration import SSMS_SERVER, SSMS_DATABASE, SSMS_DRIVER, SSMS_TRUSTED_CONNECTION, MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST, MYSQL_PORT, MYSQL_DATABASE

# logging configuration
import logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(
    r"C:\Users\Admin\PycharmProjects\capstone_etlqalabs_2025_test_automation_framework\log\transformationvalidation.log",
    mode='a',
    encoding='utf-8'
)

formatter = logging.Formatter('%(asctime)s-%(levelname)s-%(message)s')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)



class TestTransformationValidation:

    ##Database to Database validation way 2 : table to table validation
    @pytest.mark.skip
    def test_src_store_tbl_vs_tgt_store_tbl(self,connect_to_mysql_db,connect_to_ssms_db):
        logger.info("Data validation for Store table data started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = "select * from test_db.stores;"
            tgt_query = "select * from [stagging_db].[dbo].[sgt_stores];"
            validation_expected_vs_actual_table_to_table(connect_to_mysql_db, connect_to_ssms_db, src_query,tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during Store data extraction process from table : {e}")
        logger.info("Data validation for Store data completed....!!!")

    @pytest.mark.skip
    def test_filter_transformation_sales(self,connect_to_ssms_db):
        logger.info("Filter tranformation validation for sales table started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = "select * from [stagging_db].[dbo].[sgt_sales] where sale_date>='2025-09-10';"
            tgt_query = "select * from [stagging_db].[dbo].[filtered_sales];"
            validation_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_db, src_query,tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during filter transformation check : {e}")
        logger.info("Filter tranformation validation completed....!!!")

    @pytest.mark.skip
    def test_rtr_transformation_sales_high(self,connect_to_ssms_db):
        logger.info("RTR_High tranformation validation for sales table started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = "select * from [stagging_db].[dbo].[filtered_sales] where region='High';"
            tgt_query = "select * from [stagging_db].[dbo].[High_Sale];"
            validation_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_db, src_query,tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during RTR_High transformation check : {e}")
        logger.info("RTR_High tranformation validation completed....!!!")

    @pytest.mark.skip
    def test_rtr_transformation_sales_low(self,connect_to_ssms_db):
        logger.info("RTR_Low tranformation validation for sales table started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = "select * from [stagging_db].[dbo].[filtered_sales] where region='Low';"
            tgt_query = "select * from [stagging_db].[dbo].[Low_Sale];"
            validation_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_db, src_query,tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during RTR_Low transformation check : {e}")
        logger.info("RTR_Low tranformation validation completed....!!!")

    @pytest.mark.skip
    def test_aggregation_filter_sales_transformation_filtered_sales(self,connect_to_ssms_db):
        logger.info("Aggregation tranformation for filterd sales table validation for filtered sales table started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = ("select product_id, year(sale_date) as Year, month(sale_date) as Month ,"
                         "sum(quantity*price) as Total_sale from [stagging_db].[dbo].[filtered_sales] \
                        group by product_id, year(sale_date) , month(sale_date) order by Year desc, Month ;")
            tgt_query = "select * from [stagging_db].[dbo].[Monthly_sale_Summary_Source];"
            validation_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_db, src_query,tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during Aggregation tranformation check : {e}")
        logger.info("Aggregation tranformation for filterd sales table validation completed....!!!")

    @pytest.mark.skip
    def test_joiner_transformation(self,connect_to_ssms_db):
        logger.info("Joiner tranformation validation started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = ("select fs.sales_id, fs.quantity, fs.price, fs.quantity*fs.price as sales_Amount,\
                        fs.sale_date,stp.product_id,stp.product_name,sts.store_name,sts.STORE_ID\
                        from [stagging_db].[dbo].[filtered_sales] as fs inner join[stagging_db].[dbo].[sgt_product] as stp\
                        on fs.product_id=stp.product_id inner join [stagging_db].[dbo].[sgt_stores] as sts on \
                        fs.store_id=sts.store_id;")
            tgt_query = "select * from [stagging_db].[dbo].[Sales_with_Details];"
            validation_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_db, src_query,tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during Joiner tranformation check : {e}")
        logger.info("Joiner tranformation validation completed....!!!")

    @pytest.mark.skip
    def test_aggregation_inventry_transformation(self,connect_to_ssms_db):
        logger.info("Aggregation tranformation for inventry table validation started....!!!")
        try:
            tc_nm = inspect.currentframe().f_code.co_name
            src_query = ("select store_id, sum(quantity_on_hand)as Total_Inventry from sgt_inventry group  by store_id;")
            tgt_query = "select * from [dbo].[inventry_level];"
            validation_expected_vs_actual_table_to_table(connect_to_ssms_db, connect_to_ssms_db, src_query,tgt_query, tc_nm)
        except Exception as e:
            logger.error(f"Error occure during aggregation tranformation for inventry table check : {e}")
        logger.info("Aggregation tranformation for inventry table validation completed....!!!")


    """
# Stg intermedicate validation-Tranaformaton Validaton- table to table validation way 1

# 1. filter trnasformtion
#     @pytest.mark.skip
    def test_stg_sales_vs_stg_filter_sales_tbl(self,connect_to_ssms_db, connect_to_mysql_db):
        logger.info("Filter Transformation validation for Sales table data started....!!!")
        try:
            tc_nm = "Verify Filter Transformation validation on Sale table"
            validation_expected_vs_actual_extraction_process_table_to_tabe(connect_to_ssms_db, connect_to_mysql_db, "[stagging_db].[dbo].[sgt_sales]",
                                                                           "[stagging_db].[dbo].[filtered_sales]", tc_nm)
        except Exception as e:
            logger.error(f"Error occure during sales data filter validation process from table : {e}")
        logger.info("Filter Data validation for sales data completed....!!!")


        # @pytest.mark.skip
    def test_stg_sales_High_vs_stg_filter_sales_tbl(self,connect_to_ssms_db, connect_to_mysql_db):
        logger.info("RTR_High Transformation validation for Sales table data started....!!!")
        try:
            tc_nm = "Verify RTR_High Transformation validation on Sale table"
            validation_expected_vs_actual_extraction_process_table_to_tabe(connect_to_ssms_db, connect_to_mysql_db,
                                                                           "[stagging_db].[dbo].[filtered_sales]",
                                                                           "[stagging_db].[dbo].[High_Sale]",
                                                                           tc_nm)
        except Exception as e:
            logger.error(f"Error occure during sales data filter validation process from table : {e}")
        logger.info("RTR_High Transformation validation for sales data completed....!!!")


    # @pytest.mark.skip
    def test_stg_sales_Low_vs_stg_filter_sales_tbl(self,connect_to_ssms_db, connect_to_mysql_db):
        logger.info("RTR_Low Transformation validation for Sales table data started....!!!")
        try:
            tc_nm = "Verify RTR_Low Transformation validation on Sale table"
            validation_expected_vs_actual_extraction_process_table_to_tabe(connect_to_ssms_db, connect_to_mysql_db,
                                                                           "[stagging_db].[dbo].[filtered_sales]",
                                                                           "[stagging_db].[dbo].[Low_Sale]",
                                                                           tc_nm)
        except Exception as e:
            logger.error(f"Error occure during sales data filter validation process from table : {e}")
        logger.info("RTR_Low Transformation validation for sales data completed....!!!")

    # @pytest.mark.skip
    def test_aggregation_sales_tbl(self,connect_to_ssms_db, connect_to_mysql_db):
        logger.info("Aggregation Transformation validation for Sales table data started....!!!")
        try:
            tc_nm = "Verify Aggregation Transformation validation on Sale table"
            validation_expected_vs_actual_extraction_process_table_to_tabe(connect_to_ssms_db, connect_to_mysql_db,
                                                                           "[stagging_db].[dbo].[filtered_sales]",
                                                                           "[stagging_db].[dbo].[Monthly_sale_Summary_Source]",
                                                                           tc_nm)
        except Exception as e:
            logger.error(f"Error occure during Aggregation Transformation validation process from table : {e}")
        logger.info("Aggregation Transformation validation for sales data completed....!!!")


"""


