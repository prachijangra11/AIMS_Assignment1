import pandas as pd
import numpy as np

data =pd.read_csv("Grades.csv")
output_file='encoded_data.csv'

categorical_cols=data.select_dtypes(include='object').columns

print(categorical_cols, "\n")

grade_mapping={'A':8, 'A+':8,'A-':7,'B':6,'B+':6,'B-':5,'C':4,'C+':4,'C-':3,'D':2,'D+':2,'D-':1}

data['Grade_encoded']=data['Grade'].map(grade_mapping)

print(data[['Grade','Grade_encoded']])
data.to_csv(output_file, index=False)
