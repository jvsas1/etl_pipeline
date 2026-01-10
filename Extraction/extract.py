from pathlib import Path 
import pandas as pd
import json 


def extract(Source_Path):
    Raw_Data=Path(Source_Path)
    files=[]
    for x in Raw_Data.iterdir():
          if x.is_file():
            files.append(x)   
    dfs={}
    for data_files in files:
          if data_files.suffix.lower() == ".json":  
               with open(data_files, "r", encoding="utf-8") as file:  
                    json_reader = json.load(file)
                    dfs[data_files.name] = pd.DataFrame(json_reader)
          elif data_files.suffix.lower() == ".csv":  
               dfs[data_files.name] = pd.read_csv(data_files, dtype=str)
    print(f"Data Extracted! from {Source_Path}. Dataframe has been created, containing:{dfs.keys()}")
    return dfs


       





 
