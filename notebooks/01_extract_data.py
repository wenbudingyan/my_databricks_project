# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# DBTITLE 1,Task 1: Extract Data
# MAGIC %md
# MAGIC ### Task 1: Extract Data
# MAGIC 模拟生成一批文件路径，并通过 TaskValues 传递给下游

# COMMAND ----------

# DBTITLE 1,Extract and pass file paths downstream
import cowsay
from my_databricks_project import get_project_version  # 导入我们自己的项目包

# 1. 验证项目包是否成功安装
print(f"Running {get_project_version()}")
cowsay.say("Task 1 Started!")

# 2. 模拟生成数据
output_paths = [
    "/data/raw/batch_001.parquet",
    "/data/raw/batch_002.parquet",
    "/data/raw/batch_003.parquet"
]

# 3. 【关键】使用 taskValues 将列表传递给下游任务
dbutils.jobs.taskValues.set(key="file_paths", value=output_paths)
print(f"Successfully passed {len(output_paths)} paths to downstream tasks.")