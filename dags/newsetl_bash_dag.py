from airflow import DAG
from airflow.operators.bash import BashOperator 
from datetime import datetime

with DAG(
    dag_id="news_etl_bash",
    start_date=datetime(2026, 6, 1),
    schedule="@daily",
    catchup=False,
) as dag:
    run_news_etl = BashOperator(
        task_id="run_news_etl",
        bash_command="/home/murae/etlenv/bin/python /home/murae/newsetl/main.py"
)