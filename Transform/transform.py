# TRANSFORM 
import pandas as pd
from pathlib import Path
def transform(dfs,processed_path):
    dfs_transformed = {}
    map_booleans = {
    "true": True,
    "false": False,
    "yes": True,
    "no": False,
    True: True,
    False: False,
    "TRUE": True,
    "FALSE": False,
    } 
    
    Transformed_Data_Path = Path(processed_path)
    Transformed_Data_Path.mkdir(parents=True, exist_ok=True)

    for data_frame in dfs:
          if "customers_raw" in data_frame:
            dfs_transformed[data_frame] = dfs[data_frame].copy()

            
            if "phones" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["phones"] = dfs_transformed[data_frame]["phones"].astype(str)

            
            if "address" in dfs_transformed[data_frame].columns:
                data_adress_col = pd.json_normalize(dfs_transformed[data_frame]["address"])
                dfs_transformed[data_frame].drop(columns=["address"], inplace=True)
                dfs_transformed[data_frame] = pd.concat([dfs_transformed[data_frame], data_adress_col], axis=1)

      
            
            if "marketing_opt_in" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["marketing_opt_in"] = dfs_transformed[data_frame]["marketing_opt_in"].map(map_booleans)

            
            if "created_at" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["created_at"] = (
                    pd.to_datetime(dfs_transformed[data_frame]["created_at"], errors="coerce").dt.strftime("%Y-%m-%d")
                )

          elif "products_raw" in data_frame:
               dfs_transformed[data_frame] = dfs[data_frame].copy()
            
               if "active" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["active"] = dfs_transformed[data_frame]["active"].map(map_booleans)

           

               if "list_price_raw" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["list_price_raw"] = (
                    dfs_transformed[data_frame]["list_price_raw"].astype(str).str.replace("$", "", regex=False)
                )
                dfs_transformed[data_frame]["list_price_raw"] = pd.to_numeric(
                    dfs_transformed[data_frame]["list_price_raw"], errors="coerce"
                )
            
               if "weight_g" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["weight_g"] = dfs_transformed[data_frame]["weight_g"].replace("", None)
                dfs_transformed[data_frame]["weight_g"] = pd.to_numeric(
                    dfs_transformed[data_frame]["weight_g"], errors="coerce"
                )

           
               if "cost_raw" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["cost_raw"] = (
                    dfs_transformed[data_frame]["cost_raw"].astype(str).str.replace("$", "", regex=False)
                )
                dfs_transformed[data_frame]["cost_raw"] = pd.to_numeric(
                    dfs_transformed[data_frame]["cost_raw"], errors="coerce"
                )

          elif "orders_raw" in data_frame:
               dfs_transformed[data_frame] = dfs[data_frame].copy()


               if "order_ts" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["order_ts"] = (
                    pd.to_datetime(dfs_transformed[data_frame]["order_ts"], errors="coerce").dt.strftime("%Y-%m-%d %H:%M:%S")
                )

               if "product_sku" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["product_sku"] = (
                    dfs_transformed[data_frame]["product_sku"].astype(str).str.replace("sku", "SKU", regex=False)
                )

           
               if "unit_price_raw" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["unit_price_raw"] = (
                    dfs_transformed[data_frame]["unit_price_raw"].astype(str).str.replace("$", "", regex=False)
                )
                dfs_transformed[data_frame]["unit_price_raw"] = pd.to_numeric(
                    dfs_transformed[data_frame]["unit_price_raw"], errors="coerce"
                )

                if "quantity" in dfs_transformed[data_frame].columns:
                    dfs_transformed[data_frame]["quantity"] = pd.to_numeric(
                        dfs_transformed[data_frame]["quantity"], errors="coerce"
                    )

           
               if "sales_channel" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["sales_channel"] = dfs_transformed[data_frame]["sales_channel"].astype(str).str.replace("_", " ")
                dfs_transformed[data_frame]["sales_channel"] = dfs_transformed[data_frame]["sales_channel"].str.title()

           
               if "payment_method" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["payment_method"] = dfs_transformed[data_frame]["payment_method"].astype(str).str.replace("_", " ")
                dfs_transformed[data_frame]["payment_method"] = dfs_transformed[data_frame]["payment_method"].str.title()

            
               if "order_status" in dfs_transformed[data_frame].columns:
                dfs_transformed[data_frame]["order_status"] = dfs_transformed[data_frame]["order_status"].astype(str).str.title()

    dfs_transformed_renamed = {}
        
    for name, df in dfs_transformed.items():
                new_name = (
                 name.replace("raw", "transformed").replace(".csv", "").replace(".json", "")
                )
                dfs_transformed_renamed[new_name] = df 

    dfs_transformed = dfs_transformed_renamed

    for name,df in dfs_transformed.items():
            
               file_path = Transformed_Data_Path / f"{name}.csv"
               df.to_csv(file_path, index=False)
               
    return dfs_transformed





 