# Import pandas for data manipulation
import pandas as pd
# Read the 'cars.csv' file into a DataFrame.
# Sets the first column (country abbreviations) as the index.
cars = pd.read_csv('cars.csv', index_col = 0)
homelessness = pd.read_csv('state_data.csv', index_col=0)

# Import numpy for logical operations (used in the final example)
import numpy as np

# ====================================================================
# Filtering Method 1: Subsetting based on a single Boolean column (Two Steps)
# ====================================================================

# 1. Extract the "drives_right" column as a pandas Series.
# This Series contains only True/False values, where True means the country drives on the right.
dr = cars["drives_right"]

# 2. Use the Boolean Series (dr) to subset the entire 'cars' DataFrame.
# Pandas selects only the rows where the corresponding value in 'dr' is True.
sel_two_step = cars[dr]

print("--- Countries that drive on the right (Two Steps) ---")
print(sel_two_step)


# ====================================================================
# Filtering Method 2: Subsetting based on a single Boolean column (One-Liner)
# ====================================================================

# Convert the two-step logic above into a concise one-liner.
# The cars["drives_right"] part creates the Boolean Series in place,
# and cars[...] immediately uses it for selection.
sel_one_liner = cars[cars["drives_right"]]

print("\n--- Countries that drive on the right (One-Liner) ---")
print(sel_one_liner)


# ====================================================================
# Filtering Method 3: Subsetting based on a compound logical condition
# ====================================================================

# 1. Extract the "cars_per_cap" column.
cpc = cars["cars_per_cap"]

# 2. Create the compound Boolean Series:
#    - np.logical_and() combines two conditions:
#      (cpc >= 100) -> cars per capita is 100 or more
#      (cpc <= 500) -> cars per capita is 500 or less
between = np.logical_and(cpc >= 100, cpc <= 500)

# 3. Use the resulting Boolean Series ('between') to subset the 'cars' DataFrame.
medium = cars[between]

print("\n--- Countries with medium car density (100 <= cars_per_cap <= 500) ---")
print(medium)

# The Mojave Desert states
canu = ["California", "Arizona", "Nevada", "Utah"]

# Filter for rows in the Mojave Desert states
mojave_homelessness = homelessness[homelessness["state"].isin(canu)]

# See the result
print(mojave_homelessness)

# Add total col as sum of individuals and family_members
homelessness["total"] = homelessness["family_members"] + homelessness["individuals"]

# Add p_homeless col as proportion of total homeless population to the state population
homelessness["p_homeless"]  = homelessness["total"] / homelessness["state_pop"]


# See the result
print(homelessness)


# Create indiv_per_10k col as homeless individuals per 10k state pop
homelessness["indiv_per_10k"] = 10000 * homelessness["individuals"] / homelessness["state_pop"] 

# Subset rows for indiv_per_10k greater than 20
high_homelessness = homelessness[homelessness["indiv_per_10k"] > 20]

# Sort high_homelessness by descending indiv_per_10k
high_homelessness_srt = high_homelessness.sort_values("indiv_per_10k", ascending=False)

# From high_homelessness_srt, select the state and indiv_per_10k cols
result = high_homelessness_srt[["state", "indiv_per_10k"]]

# See the result
print(result)