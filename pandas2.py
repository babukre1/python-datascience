# ====================================================================
# Data Import and Setup
# ====================================================================

# Import the pandas library for data manipulation
import pandas as pd

# Read the 'cars.csv' file into a DataFrame named 'cars'.
# The 'index_col = 0' argument sets the first column (country abbreviations) as the row labels (index).
cars = pd.read_csv('cars.csv', index_col = 0)

# ====================================================================
# Selecting Rows with .loc[]
# .loc[] is primarily label-based (using row/column names)
# ====================================================================

# Print out the entire observation (row) for Japan using its index label "JPN"
print("\n--- Observation for Japan ---")
print(cars.loc["JPN"])

# Print out observations (rows) for Australia ("AUS") and Egypt ("EG")
# Note: Double brackets [['AUS', 'EG']] are used for selecting multiple rows
print("\n--- Observations for Australia and Egypt ---")
print(cars.loc[['AUS', 'EG']])

# ====================================================================
# Selecting a Single Element or Subset of a DataFrame
# (Row and Column Selection Combined)
# ====================================================================

# Print out the single value from the 'drives_right' column for the 'MOR' (Morocco) row
# Format: cars.loc[row_label, column_label]
print("\n--- 'drives_right' value for Morocco ---")
print(cars.loc['MOR', "drives_right"])

# Print a sub-DataFrame containing the 'country' and 'drives_right' columns
# for the 'RU' (Russia) and 'MOR' (Morocco) rows
# Format: cars.loc[[row_labels], [column_labels]]
print("\n--- Sub-DataFrame for Russia and Morocco (Country & Drives Right) ---")
print(cars.loc[["RU", 'MOR'], ["country","drives_right"]])

# ====================================================================
# Selecting Columns with .loc[]
# The colon (:) means "select all rows"
# ====================================================================

# Print out the 'drives_right' column.
# When selecting a single column label without double brackets [""], the output is a pandas Series.
print("\n--- 'drives_right' column as a Series ---")
print(cars.loc[:, "drives_right"])

# Print out the 'drives_right' column again.
# Using double brackets [[""]] for the column selection forces the output to be a pandas DataFrame.
print("\n--- 'drives_right' column as a DataFrame ---")
print(cars.loc[:, ["drives_right"]])

# Print out a DataFrame containing both the 'cars_per_cap' and 'drives_right' columns
print("\n--- 'cars_per_cap' and 'drives_right' columns as a DataFrame ---")
print(cars.loc[:, ["cars_per_cap","drives_right"]])


cars["name_length"] = cars["country"].apply(len)
print(cars)