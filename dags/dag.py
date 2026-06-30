from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from main import main 

with DAG(
    dag_id = 'data_gdp',
    start_date = datetime(2026, 6, 29),
    schedule = '@daily',
    catchup = False

) as dag: 
    run_pipeline = PythonOperator(
        task_id = 'run_pipeline',
        python_callable = main
    )