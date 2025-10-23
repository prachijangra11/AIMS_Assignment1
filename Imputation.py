import pandas as pd 
import numpy as np

data= {
    'ID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
    'Age': [45, 22, 31, None, 58, 39, 25, 51, 29, 63, 33, 48, 27, None, 40],
    'Income': [55, None, 68, 42, 110, 75, 35, 95, 48, None, 59, 85, 39, 62, 70],
    'Region': ['North', 'South', 'North', 'East', 'West', 'North', np.nan, 'West', 'East', 'South', 'North', np.nan, 'South', 'East', 'West'],
    'Satisfaction Score': [8, 5, None, 7, 9, 6, 4, None, 6, 10, 7, 8, 5, 7, 9]
}

# Imputation using mean
df= pd.DataFrame(data)

mean_Age=df["Age"].mean()
df_mean_imputed= df.copy()
df_mean_imputed["Age"]= df_mean_imputed["Age"].fillna(mean_Age)

# Imputation using median
median_Income= df["Income"].median()
df_median_imputed=df.copy()
df_median_imputed["Income"]= df_median_imputed["Income"].fillna(median_Income)

# Imputation using mode
mode_Region= df["Region"].mode()[0]
mode_Satisfaction_Score= df["Satisfaction Score"].mode()[0]

df_mode_imputed= df.copy()

df_mode_imputed["Region"]= df_mode_imputed["Region"].fillna(mode_Region)
df_mode_imputed["Satisfaction Score"]= df_mode_imputed["Satisfaction Score"].fillna(mode_Satisfaction_Score)

output_file = "ImputedData.csv"
df.to_csv(output_file, index=False)
