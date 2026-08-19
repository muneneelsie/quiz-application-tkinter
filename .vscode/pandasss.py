import numpy as np
import pandas as pd

exam_data = {
    'name': [
        'Anastasia',
        'Dima',
        'Katherine',
        'James',
        'Emily',
        'Michael',
        'Matthew',
        'Laura',
        'Kevin',
        'Jonas',
    ],
    'score': [12.5, 9, 16.5, np.nan, 9, 20, 14.5, np.nan, 8, 19],
    'attempts': [1, 3, 2, 3, 2, 3, 1, 1, 2, 1],
    'qualify': ['yes', 'no', 'yes', 'no', 'no', 'yes', 'yes', 'no', 'no', 'yes'],
}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

df = pd.DataFrame(exam_data, index=labels)
print("--- Initial DataFrame ---")
print(df)

print("\n--- 1. First Three Rows ---")
print(df.head(3))

df_cleaned = df.dropna()
print("\n--- 2. DataFrame After Deleting NaN Rows ---")
print(df_cleaned)

name_score = df[['name', 'score']]
print("\n--- 3. Extracted 'name' and 'score' Columns ---")
print(name_score)

df.loc['k'] = [
    'Suresh',
    15.5,
    1,
    'yes',
]  
print("\n--- 4. DataFrame After Adding Row 'k' ---")
print(df)

df = df.drop(columns=['attempts'])
print("\n--- 5. DataFrame After Dropping 'attempts' Column ---")
print(df)

df['Success'] = (df['score'] > 10).astype(int)
print("\n--- 6. DataFrame With 'Success' Column ---")
print(df)