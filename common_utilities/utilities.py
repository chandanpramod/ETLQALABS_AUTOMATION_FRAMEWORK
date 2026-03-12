import pandas as pd
import pytest
from sqlalchemy import create_engine
import pydoc

from config.etl_configuration import SSMS_SERVER, SSMS_DATABASE, SSMS_DRIVER, SSMS_TRUSTED_CONNECTION, \
    MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST, MYSQL_PORT, MYSQL_DATABASE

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
    r"C:\Users\Admin\PycharmProjects\capstone_etlqalabs_2025_test_automation_framework\log\utilities.log",
mode='a',
    encoding='utf-8')
logger.addHandler(file_handler)


#file to table validation
def validation_expected_vs_actual_extraction_process_file_to_table(file_path, file_type, sms_db_con, tgt_query, tc_nm):
    global df_expected, df_actual
    logger.info(f"Data extraction started from {file_type} file ")
    try:
        if file_type == '.csv':
            df_expected = pd.read_csv(file_path)
            # print("df_expected")
        elif file_type == '.json':
            df_expected = pd.read_json(file_path)
            # print(df_expected)
        elif file_type == '.xml':
            df_expected = pd.read_xml(file_path)
            # print(df_expected)
            # logger.info(f"Data extracted successfully from file : {df_expected}")
    except Exception as e:
        logger.error(f"Error Occure diring data extraction from file...!! {e}",)
        raise
    logger.info(f"Data extracted successfully from file : {df_expected}")

    logger.info(f"Data extraction started from target table ")
    try:
        df_actual = pd.read_sql(tgt_query, sms_db_con)
        # print(df_actual)
        logger.info(f"Data extracted successfully from target table : {df_actual}")

        # Source - Target
        df_extra_in_src = df_expected[~df_expected.apply(tuple, axis=1).isin(df_actual.apply(tuple, axis=1))]
        df_extra_in_src.to_csv(f"differences/Source_Extra_record_{tc_nm}.csv", index=False)

        # Source - Target
        df_extra_in_trg = df_actual[~df_actual.apply(tuple, axis=1).isin(df_expected.apply(tuple, axis=1))]
        df_extra_in_trg.to_csv(f"differences/Target_Extra_record_{tc_nm}.csv", index=False)

        assert df_actual.equals(df_expected), f"{tc_nm} fails as data not matches between source and target"

    except Exception as e:
        logger.error(f"{tc_nm} fails during data testing process source and target {e}")
        pytest.fail()
    logger.info("Data validation successful. Actual and Expected data match.")






# validation_expected_vs_actual_extraction_process(r"test_data\sales_data.csv",'.csv',"sms_db_con","sgt_sales","TC_1")

# #table to table Vlidation
# """
#
#   def test_store_mysql_vs_stg_supplier_tbl(self):
#         logger.info("Data validation for store data started....!!!")
#         try:
#             sourece_query="select * from stores;"
#             df_expected_store_data=pd.read_sql(sourece_query,mysql_engine)
#             stagging_qyery="select * from [stagging_db].[dbo].[sgt_stores];"
#             df_actual_store=pd.read_sql(stagging_qyery,sms_db_con)
#             assert df_expected_store_data.equals(df_actual_store),"Store Data matches"
#         except Exception as e:
#             logger.error(f"Error occure during stre data extraction process from source : {e}")
#
#         logger.info("Data validation for store data completed....!!!")


# #table to table Vlidation
# """
def validation_expected_vs_actual_extraction_process_table_to_tabe(src_db_connection,stg_db_connection,src_tbl_nm,tgt_tbl_nm, tc_nm):
    global df_expected_tbl, df_actual_tbl
    #Source table ientification and reading

    logger.info(f"Data extraction started from source table ")
    try:
        if src_tbl_nm == "test_db.stores":
            src_query=f"select * from {src_tbl_nm}"
            df_expected_tbl = pd.read_sql(src_query,mysql_engine)
            # print(df_expected_str_tbl)
            logger.info(f"Filter_High Data extracted successfully from {src_tbl_nm} table : {df_expected_tbl}")

        elif src_tbl_nm == "[stagging_db].[dbo].[sgt_sales]":
            src_query = f"select * from {src_tbl_nm} where sale_date>='2025-09-10';"
            df_expected_tbl = pd.read_sql(src_query, sms_db_con)
            logger.info(f"Filter_High Data extracted successfully from {src_tbl_nm} table : {df_expected_tbl}")

        elif tgt_tbl_nm == "[stagging_db].[dbo].[High_Sale]":
            src_query = f"select * from {src_tbl_nm} where region='High';"
            df_expected_tbl = pd.read_sql(src_query, sms_db_con)
            logger.info(f"RTR_High Data extracted successfully from {src_tbl_nm} table : {df_expected_tbl}")
            # print(df_actual_str_tbl)

        elif tgt_tbl_nm == "[stagging_db].[dbo].[Low_Sale]":
            src_query = f"select * from {src_tbl_nm} where region='Low';"
            df_expected_tbl = pd.read_sql(src_query, sms_db_con)
            logger.info(f"RTR_Low Data extracted successfully from {src_tbl_nm} table : {df_expected_tbl}")
            # print(df_actual_str_tbl)

        elif tgt_tbl_nm == "[stagging_db].[dbo].[Monthly_sale_Summary_Source]":
            src_query = f"select product_id, year(sale_date) as Year, month(sale_date) as Month ,sum(quantity*price) as Total_sale from {src_tbl_nm} group by product_id, year(sale_date) , month(sale_date) order by Year desc, Month ;"
            df_expected_tbl = pd.read_sql(src_query, sms_db_con)
            logger.info(f"Aggregated Data extracted successfully from {src_tbl_nm} table : {df_expected_tbl}")
            # print(df_actual_str_tbl)

        elif tgt_tbl_nm == "[stagging_db].[dbo].[Sales_with_Details]":
            src_tbl_nm=[]
            src_query = f"select fs.sales_id, fs.quantity, fs.price, fs.quantity*fs.price as sales_Amount,fs.sale_date,stp.product_id,stp.product_name,sts.store_name,sts.STORE_ID from [stagging_db].[dbo].[filtered_sales] as fs inner join[stagging_db].[dbo].[sgt_product] as stp on fs.product_id=stp.product_id inner join [stagging_db].[dbo].[sgt_stores] as sts on fs.store_id=sts.store_id;"
            df_expected_tbl = pd.read_sql(src_query, sms_db_con)
            logger.info(f"Joiner transformation Data extracted successfully from {src_tbl_nm} table : {df_expected_tbl}")
            # print(df_actual_str_tbl)
        else:
            logger.error(f"Invalid source database connection...!! ")
    except Exception as e:
        logger.error(f"Error Occure during data extraction from source/stagging table...!! {e}",)

# target table identification and reading


    logger.info(f"Data extraction started from target table ")
    try:
        if tgt_tbl_nm == "[stagging_db].[dbo].[sgt_stores]":
            tgt_query=f"select * from {tgt_tbl_nm}"
            df_actual_tbl = pd.read_sql(tgt_query,sms_db_con)
            # print(df_actual_tbl)
            logger.info(f"Data extracted successfully from SSMS stagging table : {df_actual_tbl}")
            assert df_expected_tbl.equals(df_actual_tbl), "Data not matches between SRC and STG table"

        elif tgt_tbl_nm == "[stagging_db].[dbo].[filtered_sales]":
            tgt_query = f"select * from {tgt_tbl_nm}"
            df_actual_tbl = pd.read_sql(tgt_query, sms_db_con)
            # print(df_actual_str_tbl)
            logger.info(f"Data extracted successfully from source table : {df_actual_tbl}")
            assert df_expected_tbl.equals(df_actual_tbl), "Data not matches between SRC and STG table"

        elif tgt_tbl_nm == "[stagging_db].[dbo].[High_Sale]":
            tgt_query = f"select * from {tgt_tbl_nm}"
            df_actual_tbl = pd.read_sql(tgt_query, sms_db_con)
            # print(df_actual_str_tbl)
            logger.info(f"RTR_High Data extracted successfully from {tgt_tbl_nm} table : {df_actual_tbl}")
            assert df_expected_tbl.equals(df_actual_tbl), "Data not matches between SRC and TGT table"

        elif tgt_tbl_nm == "[stagging_db].[dbo].[Low_Sale]":
            tgt_query = f"select * from {tgt_tbl_nm}"
            df_actual_tbl = pd.read_sql(tgt_query, sms_db_con)
            # print(df_actual_str_tbl)
            logger.info(f"RTR_High Data extracted successfully from {tgt_tbl_nm} table : {df_actual_tbl}")
            assert df_expected_tbl.equals(df_actual_tbl), "Data not matches between SRC and TGT table"

        elif tgt_tbl_nm == "[stagging_db].[dbo].[Monthly_sale_Summary_Source]":
            tgt_query = f"select * from {tgt_tbl_nm}"
            df_actual_tbl = pd.read_sql(tgt_query, sms_db_con)
            # print(df_actual_str_tbl)
            logger.info(f"Aggregated Data extracted successfully from {tgt_tbl_nm} table : {df_actual_tbl}")
            assert df_expected_tbl.equals(df_actual_tbl), "Data not matches between SRC and TGT table"


    except Exception as e:
        logger.error(f"Error occures during data extraction from SSMS stagging table...!! {e}", )

    logger.info("Data validation successful. Actual and Expected data match.")



# Another way for table to table validation

#Monthly Sales Summary table
def validation_monthly_sales_summary_expected_vs_actual_table_to_table(src_db_connection,tgt_db_connection,src_query,tgt_query, tc_nm):
    logger.info(f" Data Validation started for :- table to table validation ")
    try:
        df_expected=pd.read_sql(src_query,src_db_connection)
        df_expected = df_expected.sort_index(axis=1).sort_values(by=list(df_expected.columns)).reset_index(drop=True)
        logger.info(f"Source table :- {df_expected}")

        df_actual=pd.read_sql(tgt_query,tgt_db_connection)
        df_actual = df_actual.rename(columns={"Total_sales": "Total_sale"})
        df_actual = df_actual.sort_index(axis=1).sort_values(by=list(df_actual.columns)).reset_index(drop=True)
        logger.info(f"Target table :- {df_actual}")

        # Source - Target
        df_extra_in_src = df_expected[~df_expected.apply(tuple, axis=1).isin(df_actual.apply(tuple, axis=1))]
        df_extra_in_src.to_csv(f"differences/Source_Extra_record_{tc_nm}.csv", index=False)


        # Target - Source
        df_extra_in_trg = df_actual[~df_actual.apply(tuple, axis=1).isin(df_expected.apply(tuple, axis=1))]
        df_extra_in_trg.to_csv(f"differences/Target_Extra_record_{tc_nm}.csv", index=False)


        assert df_actual.equals(df_expected), f"{tc_nm} fails as data not matches between source and target"

    except Exception as e:
        logger.error(f"{tc_nm} fails during data testing process source and target {e}")
        pytest.fail()
    logger.info("Data validation successful. Actual and Expected data match.")




#Fact sale

def validation_fact_sale_expected_vs_actual_table_to_table(src_db_connection,tgt_db_connection,src_query,tgt_query, tc_nm):
    logger.info(f" Data Validation started for :- table to table validation ")
    try:
        df_expected=pd.read_sql(src_query,src_db_connection).astype(str)
        df_expected = df_expected.rename(columns={"sales_Amount": "total_sales"})
        df_expected = df_expected.sort_index(axis=1).sort_values(by=list(df_expected.columns)).reset_index(drop=True)
        logger.info(f"Source table :- {df_expected}")

        df_actual=pd.read_sql(tgt_query,tgt_db_connection).astype(str)
        df_actual = df_actual.sort_index(axis=1).sort_values(by=list(df_actual.columns)).reset_index(drop=True)
        logger.info(f"Target table :- {df_actual}")

        # Source - Target
        df_extra_in_src = df_expected[~df_expected.apply(tuple, axis=1).isin(df_actual.apply(tuple, axis=1))]
        df_extra_in_src.to_csv(f"differences/Source_Extra_record_{tc_nm}.csv", index=False)


        # Target - Source
        df_extra_in_trg = df_actual[~df_actual.apply(tuple, axis=1).isin(df_expected.apply(tuple, axis=1))]
        df_extra_in_trg.to_csv(f"differences/Target_Extra_record_{tc_nm}.csv", index=False)


        assert df_actual.equals(df_expected), f"{tc_nm} fails as data not matches between source and target"

    except Exception as e:
        logger.error(f"{tc_nm} fails during data testing process source and target {e}")
        pytest.fail()
    logger.info("Data validation successful. Actual and Expected data match.")



#Fact_Inventry

def validation_expected_vs_actual_table_to_table(src_db_connection,tgt_db_connection,src_query,tgt_query, tc_nm):
    logger.info(f" Data Validation started for :- table to table validation ")
    try:
        df_expected=pd.read_sql(src_query,src_db_connection).astype(str)
        df_expected = df_expected.sort_index(axis=1).sort_values(by=list(df_expected.columns)).reset_index(drop=True)
        logger.info(f"Source table :- {df_expected}")

        df_actual=pd.read_sql(tgt_query,tgt_db_connection).astype(str)
        df_actual = df_actual.sort_index(axis=1).sort_values(by=list(df_actual.columns)).reset_index(drop=True)
        logger.info(f"Target table :- {df_actual}")

        # Source - Target
        df_extra_in_src = df_expected[~df_expected.apply(tuple, axis=1).isin(df_actual.apply(tuple, axis=1))]
        df_extra_in_src.to_csv(f"differences/Source_Extra_record_{tc_nm}.csv", index=False)


        # Target - Source
        df_extra_in_trg = df_actual[~df_actual.apply(tuple, axis=1).isin(df_expected.apply(tuple, axis=1))]
        df_extra_in_trg.to_csv(f"differences/Target_Extra_record_{tc_nm}.csv", index=False)


        assert df_actual.equals(df_expected), f"{tc_nm} fails as data not matches between source and target"

    except Exception as e:
        logger.error(f"{tc_nm} fails during data testing process source and target {e}")
        pytest.fail()
    logger.info("Data validation successful. Actual and Expected data match.")



#Fact_inventory_levels_by_store

def validation_inventory_levels_by_store_expected_vs_actual_table_to_table(src_db_connection,tgt_db_connection,src_query,tgt_query, tc_nm):
    logger.info(f" Data Validation started for :- table to table validation ")
    try:
        df_expected=pd.read_sql(src_query,src_db_connection).astype(str)
        df_expected = df_expected.sort_index(axis=1).sort_values(by=list(df_expected.columns)).reset_index(drop=True)
        logger.info(f"Source table :- {df_expected}")

        df_actual=pd.read_sql(tgt_query,tgt_db_connection).astype(str)
        df_actual = df_actual.rename(columns={"total_inventory": "Total_Inventry"})
        df_actual = df_actual.sort_index(axis=1).sort_values(by=list(df_actual.columns)).reset_index(drop=True)
        logger.info(f"Target table :- {df_actual}")

        # Source - Target
        df_extra_in_src = df_expected[~df_expected.apply(tuple, axis=1).isin(df_actual.apply(tuple, axis=1))]
        df_extra_in_src.to_csv(f"differences/Source_Extra_record_{tc_nm}.csv", index=False)


        # Target - Source
        df_extra_in_trg = df_actual[~df_actual.apply(tuple, axis=1).isin(df_expected.apply(tuple, axis=1))]
        df_extra_in_trg.to_csv(f"differences/Target_Extra_record_{tc_nm}.csv", index=False)


        assert df_actual.equals(df_expected), f"{tc_nm} fails as data not matches between source and target"

    except Exception as e:
        logger.error(f"{tc_nm} fails during data testing process source and target {e}")
        pytest.fail()
    logger.info("Data validation successful. Actual and Expected data match.")

#Meta-data validation/ Schema Validation /
# 1. Target table existace:-

def metadata_validation_tgt_tbl_existance(db_conn,expected_tbl_list,db_name):
    tbl_query=f"SELECT * FROM {db_name}.INFORMATION_SCHEMA.TABLES WHERE TABLE_TYPE = 'BASE TABLE';"
    df=pd.read_sql(tbl_query,db_conn)
    actual_tbl_list=df['TABLE_NAME'].tolist()
    logger.info(f'Actual Table list is : {actual_tbl_list}')
    missing_tbl_list=[]
    for tbl in actual_tbl_list:
        if tbl not in expected_tbl_list:
            missing_tbl_list.append(tbl)
    return missing_tbl_list

# 1. Target table colum_name:-
def metadata_validation_tgt_tbl_columns(db_conn,expected_col_list,db_name,tgt_tbl_name):
    tbl_query=f"SELECT * FROM {db_name}.INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = '{tgt_tbl_name}' AND TABLE_SCHEMA = 'dbo';"
    df=pd.read_sql(tbl_query,db_conn)
    actual_col_list=df['COLUMN_NAME'].tolist()
    logger.info(f'Actual list of columns : {actual_col_list}')
    missing_col_list=[]
    for tbl in actual_col_list:
        if tbl not in expected_col_list:
            missing_col_list.append(tbl)
    return missing_col_list

# Below method will be used if all col are fetched from src to tgt one to one mapping
# def metadata_validation_tgt_tbl_columns(trg_db_name, tgt_tbl_name,tgt_db_conn, src_db_name, src_tbl_name, src_db_conn):
#
#     tgt_tbl_query = f"SELECT * FROM {trg_db_name}.INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = '{tgt_tbl_name}' AND TABLE_SCHEMA = 'dbo';"
#     df_tgt = pd.read_sql(tgt_tbl_query, tgt_db_conn)
#     actual_col_list = df_tgt['COLUMN_NAME'].tolist()
#     logger.info(f'Actual list of columns : {actual_col_list}')
#
#     src_query = f"SELECT * FROM {src_db_name}.INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = '{src_tbl_name}' AND TABLE_SCHEMA = 'dbo';"
#     df_src = pd.read_sql(src_query, src_db_conn)
#     expected_col_list = df_src['COLUMN_NAME'].tolist()
#     logger.info(f'Expected list of columns : {expected_col_list}')
#
#     missing_col_list = []
#     for col in actual_col_list:
#         if col not in expected_col_list:
#             missing_col_list.append(col)
#     return missing_col_list

# 1. Target table colum_datatype:-
def metadata_validation_tgt_tbl_columns_datatype(db_conn,expected_datatype_list,db_name,tgt_tbl_name):
    tbl_query=f"SELECT * FROM {db_name}.INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = '{tgt_tbl_name}' AND TABLE_SCHEMA = 'dbo';"
    df=pd.read_sql(tbl_query,db_conn)
    actual_datatype_list=df['DATA_TYPE'].tolist()
    logger.info(f'Actual list of columns data types : {actual_datatype_list}')
    missing_datatype_list=[]
    for tbl in actual_datatype_list:
        if tbl not in expected_datatype_list:
            missing_datatype_list.append(tbl)
    return missing_datatype_list

#Data Quality Check:
# Dulpicate check in files

def duplicate_check_colmswise_from_file(file_path, file_type, col_nm):
    logger.info(f"Started Duplicates checks for {file_type} file ")
    try:
        if file_type == '.csv':
            df = pd.read_csv(file_path)

        elif file_type == '.json':
            df = pd.read_json(file_path)

        elif file_type == '.xml':
            df = pd.read_xml(file_path)

        else:
            raise ValueError(f"Unsupported file format..!!")

        # logger.info(f"Data from file is is : {df}")

        df_duplicate_file_col = df[col_nm].duplicated().any()

        if df_duplicate_file_col:
            return False
        else:
            return True

    except Exception as e:
        logger.error(f"Error Occure during duplicate check in file columns :- {e}",)
        # pytest.fail()



def duplicate_check_overall_file(file_path, file_type):
    logger.info(f"Started Duplicates checks for {file_type} file ")
    try:
        if file_type == '.csv':
            df = pd.read_csv(file_path)

        elif file_type == '.json':
            df = pd.read_json(file_path)

        elif file_type == '.xml':
            df = pd.read_xml(file_path)

        else:
            raise ValueError(f"Unsupported file format..!!")

        logger.info(f"Data from file is is : {df}")

        df_duplicate_file = df.duplicated().any()

        logger.info(f"Duplicates checks for {file_type} file completed ")
        if df_duplicate_file==True:
            return True
        else:
            return False

    except Exception as e:
        logger.error(f"Error Occure during duplicate check in file columns :- {e}",)




