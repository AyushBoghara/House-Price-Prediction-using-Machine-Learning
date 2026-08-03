import pandas as pd
from sklearn.preprocessing import OneHotEncoder

# 1. Using Pandas

data = {
    'Employee_ID': [10, 20, 15, 25, 30],
    'Gender': ['M', 'F', 'F', 'M', 'F'],
    'Remarks': ['Good', 'Nice', 'Good', 'Great', 'Nice']
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

encoded_df = pd.get_dummies(df,drop_first=True,columns=['Employee_ID','Remarks'])

print(encoded_df)

"""
output:
    
Original Data:
   Employee_ID Gender Remarks
0           10      M    Good
1           20      F    Nice
2           15      F    Good
3           25      M   Great
4           30      F    Nice
  Gender  Employee_ID_15  Employee_ID_20  Employee_ID_25  Employee_ID_30  Remarks_Great  Remarks_Nice
0      M           False           False           False           False          False         False
1      F           False            True           False           False          False          True
2      F            True           False           False           False          False         False
3      M           False           False            True           False           True         False
4      F           False           False           False            True          False          True


2. Using Scikit Learn Library

Scikit-learn (sklearn) provides the OneHotEncoder function 
to convert categorical variables into binary columns for 
machine learning models.

Converts categorical data into binary format

Automatically identifies categories

Useful for machine learning preprocessing

select_dtypes() helps select categorical columns automatically


"""

categorical_columns = df.select_dtypes(include=['object']).columns

encoder = OneHotEncoder(sparse_output=False)
encoder_data = encoder.fit_transform(df[categorical_columns])
encoded_df = pd.DataFrame(encoder_data,columns=encoder.get_feature_names_out(categorical_columns))

final_df = pd.concat(
    [df.drop(columns=categorical_columns), encoded_df],
    axis=1
)
print(categorical_columns)
print(final_df)
