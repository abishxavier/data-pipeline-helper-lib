import pandas as pd

def remove_null_values(df, columns):
    return df.dropna(subset=columns)

#remove rows with null values from specified columns

def remove_duplicates(df, subset=None):
    return df.drop_duplicates(subset=subset)

#removes duplicates rows from the Dataframe