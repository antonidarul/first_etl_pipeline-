from sqlalchemy import create_engine
import pandas as pd 
from sqlalchemy.types import Numeric



def load(df1, df2):
    # df1, df2= transform()

    # load df1 to csv
    df1.to_csv('usd.csv')

    engine = create_engine(
        'postgresql://admin:123456@postgres_etl:5432/etl_db_idr'
    )

    df2.to_sql(
        name='gdp_data_idr',
        con=engine,
        if_exists='replace',
        index=False,
        dtype={
            "gdp_nominal_idr": Numeric(25,2),
            "gdp_per_capita_idr": Numeric(25,2),
            "gdp_ppp_idr": Numeric(25,2),
            "gdp_per_capita_ppp_idr": Numeric(25,2),
            "gdp_ppp_share_idr": Numeric(25,2),
        }
    )
    return df1, df2



# API_KEYS=BsGmIKbh7HBag716AlrDzpZwZLKSCuXyG2XqJTIv