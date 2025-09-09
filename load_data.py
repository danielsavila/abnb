from dotenv import load_dotenv
import os
import pandas as pd
from databricks import sql 

# loading in datafrom databricks
load_dotenv()

citynames = ["ny", "la", "chicago", "toronto"]
filetypes = ["_future_rates", "_past_rates", "_listings", "_reviews"]

combined = []
for city in citynames:
  for file in filetypes:
    value = city + file
    combined.append(value)

  
df = pd.DataFrame()
with sql.connect(server_hostname = os.getenv("DATABRICKS_SERVER_HOSTNAME"),
                 http_path       = os.getenv("DATABRICKS_HTTP_PATH"),
                 access_token    = os.getenv("DATABRICKS_TOKEN")) as connection:

  with connection.cursor() as cursor:
    for file in combined:
        cursor.execute(f"SELECT * FROM workspace.abnb_data.{file}")
        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]
        sql_file = pd.DataFrame(rows, columns=columns)
        sql_file["city"] = file[0:2]
        df = pd.concat([df, sql_file])


'''
questions I might be interested in...
1) how many listings are in the total dataset across all cities?
2) how many listings are in each city seperately?
'''
