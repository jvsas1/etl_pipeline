from Extraction.extract import extract
from Transform.transform import transform
from Load.load import load

source_path = "Raw_Data"
processed_path ="Processed_Data"
db_path ="Database/data.db"

def main():
    dfs = extract(source_path)
    dfs_transformed = transform(dfs, processed_path)
    load(dfs_transformed, db_path)

if __name__ == "__main__":
    main()

       





 
