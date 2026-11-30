from airflow.sdk import dag, task
from datetime import datetime, timedelta
import sys

sys.path.append('/opt/airflow/api-request')
from insert_records import main
default_args = {
    'description':'A DAG to orchestrate data',
    'start_date':datetime(2025, 4, 30),
    'catchup':False,
}

@dag(
    dag_id='api-orchestrator',
    default_args=default_args,
    schedule=timedelta(minutes=800)
)

def dag():
    @task(task_id="example")
    def run_ingestion():
        main()
    run_ingestion()
dag()    
