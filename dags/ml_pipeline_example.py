from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id=\"ml_pipeline_example\",
    start_date=datetime(2023, 1, 1),
    schedule_interval=None,
    catchup=False,
    tags=[\"mlops\", \"example\"],
) as dag:
    start_task = BashOperator(
        task_id=\"start\",
        bash_command=\"echo \"Starting ML pipeline\"\",
    )

    data_ingestion = BashOperator(
        task_id=\"data_ingestion\",
        bash_command=\"python scripts/data_ingestion.py\",
    )

    feature_engineering = BashOperator(
        task_id=\"feature_engineering\",
        bash_command=\"python scripts/feature_engineering.py\",
    )

    model_training = BashOperator(
        task_id=\"model_training\",
        bash_command=\"python scripts/model_training.py\",
    )

    model_deployment = BashOperator(
        task_id=\"model_deployment\",
        bash_command=\"python scripts/model_deployment.py\",
    )

    end_task = BashOperator(
        task_id=\"end\",
        bash_command=\"echo \"ML pipeline finished\"\",
    )

    start_task >> data_ingestion >> feature_engineering >> model_training >> model_deployment >> end_task
