import numpy as np
column_names = ["Elanor","Chidi","Tahani","Jason"]
random_data = np.random.randint(low = 0, high = 101,size=(3,4))
df = DataFrame(data=random_data, columns=column_names)
print("Entire DataFrame:\n", df)
print("\nValue in row #1 of 'Elanor' column:", df.loc[1, "Elanor"])
df ["Janet"] = df["Tahani"] + df["Jason"]
print("\nDataFrame after adding 'Janet' column:\n", df)