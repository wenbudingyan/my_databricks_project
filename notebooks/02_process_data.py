# Databricks notebook source
# DBTITLE 1,Task 2: Process Data
# MAGIC %md
# MAGIC ### Task 2: Process Data
# MAGIC 接收上游传递的文件路径列表并进行处理

# COMMAND ----------

# DBTITLE 1,Process files passed from upstream task
# 1. 【关键】从上游任务获取 taskValues
# 注意：这里假设上游任务的 task_key 是 "extract_data"
paths = dbutils.jobs.taskValues.get(taskKey="extract_data", key="file_paths")

print(f"Received {len(paths)} files to process:")
for path in paths:
    # 模拟处理逻辑
    print(f"  -> Processing: {path}")
    
print("Task 2 Completed Successfully!")