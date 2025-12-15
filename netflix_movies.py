import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Assuming 'netflix_data.csv' is in your environment
netflix_df = pd.read_csv("netflix_data.csv")

# 1. Create the Boolean mask using standard Pandas operators (& and |) 
#    and parentheses for order of operations.
# The result is a single Boolean Series.
is_1990s = (netflix_df["release_year"] >= 1990) & (netflix_df["release_year"] < 2000)

# 2. Use the Boolean Series to filter the DataFrame
movies_1990s = netflix_df[is_1990s]

# 3. Get the mode of the 'duration' column for this filtered DataFrame
duration = movies_1990s["duration"].mode()[0]
print(duration)

action_movies = movies_1990s[np.logical_and(movies_1990s["genre"] == "Action", movies_1990s["type"] == "Movie")]

short_movie_count = len(action_movies[action_movies["duration"] < 90])
print(short_movie_count)