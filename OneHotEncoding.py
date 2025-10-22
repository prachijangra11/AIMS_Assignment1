import pandas as pd
import numpy as np
 
df= pd.read_csv("student-por.csv")

df_encoded= df.copy()
cols_to_encode=["Mjob", "Fjob"]

for col in cols_to_encode:
    unique_values= df_encoded[col].unique()

    for val in unique_values:
        new_col_name=f"{col}_{val}"
        df_encoded[new_col_name]= np.where(df_encoded[col]==val, 1, 0)

df_encoded = df_encoded.drop(columns=cols_to_encode)

print(df_encoded.head())

df_encoded.to_csv("onehotencoding.csv", index= False)