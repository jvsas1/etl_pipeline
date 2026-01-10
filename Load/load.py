from pathlib import Path 

from sqlalchemy import create_engine

def load(dfs_transformed,db_path):
    
    database_Path = Path(db_path)
    database_Path.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(f"sqlite:///{database_Path}", echo=False)

    for file in dfs_transformed:
       
        table_name = (
            file.replace(".csv", "")
            .replace(".json","")
            .replace("_transformed", "")
            .replace("transformed", "")
            .strip("_")
        )
        
        dfs_transformed[file].to_sql(name=table_name, con=engine, if_exists="replace", index=False)