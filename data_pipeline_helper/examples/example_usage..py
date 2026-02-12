from data_pipeline_helper import remove_null_values, load_csv_to_dataframe, build_select_query

#Example load data and clean it

print("Example 1: Data cleaning")
file_path = "sample_data.csv"
df= load_csv_to_dataframe(file_path)
print("Original Dataframe")
print(df)

cleaned_df = remove_null_values(df,['column1'])
print("\nDataframe after cleaning null values")
print(cleaned_df)

#Example2 build a sql query

print("\nExample 2: SQL Query Builder")
query= build_select_query("mytable",["column1","column2"],"column1>10")
print("Generated SQL query")
print(query)