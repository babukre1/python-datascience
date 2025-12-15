# Import the pandas library, which is essential for working with DataFrames
import pandas as pd

# ====================================================================
# Part 1: Creating a DataFrame from Python lists and a dictionary
# ====================================================================

# Pre-defined lists containing data for our columns
# names = ['United States', 'Australia', 'Japan', 'India', 'Russia', 'Morocco', 'Egypt']
# dr = [True, False, False, False, True, True, True] # drives_right column data
# cpc = [809, 731, 588, 18, 200, 70, 45] # cars_per_cap column data

# # Create a dictionary where keys become column names and values are the lists above
# cars_dict = {
#     'country': names,
#     'drives_right': dr,
#     'cars_per_cap': cpc
# }

# # Build the DataFrame 'cars' from the dictionary.
# # Initially, the row labels are the default sequential integers (0, 1, 2, ...).
# cars = pd.DataFrame(cars_dict)

# print("--- DataFrame created with default integer index ---")
# print(cars)

# # ====================================================================
# # Part 2: Customizing the Row Labels (Index)
# # ====================================================================

# # Define the custom row labels (country abbreviations)
# row_labels = ['US', 'AUS', 'JPN', 'IN', 'RU', 'MOR', 'EG']

# # Assign the custom labels to the DataFrame's index
# cars.index = row_labels

# print("\n--- DataFrame with custom string index ---")
# print(cars)

# # ====================================================================
# # Part 3: Loading a DataFrame from a CSV file
# # ====================================================================

# # ----------------- Step 3a: Incorrect CSV Import -----------------

# # Import the cars.csv data without specifying which column should be the index.
# # Pandas defaults to creating a new column for the old index and uses integer indices.
# # (Assuming 'cars.csv' is the file corresponding to the data shown in your previous interaction)
# print("\n--- DataFrame imported WITHOUT 'index_col = 0' ---")
# # cars = pd.read_csv('cars.csv') # Kept as a comment to avoid an actual FileNotFoundError
# # print(cars) # The printout would show an extra column named 'Unnamed: 0'

# # ----------------- Step 3b: Correct CSV Import -----------------

# # Fix the import by telling pandas to use the first column (index 0) of the CSV
# # file as the DataFrame's index (row labels). This correctly formats the data.
# print("\n--- DataFrame imported WITH 'index_col = 0' (The Correct Way) ---")
# # cars_fixed = pd.read_csv('cars.csv', index_col = 0) # Kept as a comment for execution safety
# # print(cars_fixed) # The printout would match the structure from Part 2.
# # Since we can't actually load the file, we'll print the one we built:
# print(cars)