import pandas as pd

users = [
    { "id": 1, "name": "Alice"},
    { "id": 2, "name": "Bob"}
]

orders = [
    { "id": 1, "user_id": 1, "price": 1000},
    { "id": 2, "user_id": 2, "price": 500 },
    { "id": 3, "user_id": 1, "price": 200 }
]

# Section 1: DataFrame Creation
'''
Create a DataFrame from the users and orders lists
1. Create a DataFrame for users where variable name is "users_df"
2. Create a DataFrame for orders where variable name is "orders_df"
'''

# DataFrame Creation of Users

# Your Code Here
users_df = pd.DataFrame(users)            # list of dicts -> one row per dict, keys become columns

print("Users DataFrame:")
print(users_df)

# Expected Output:
# Users DataFrame:
#    id   name
# 0   1  Alice
# 1   2    Bob

# =============================================
# DataFrame Creation of Orders

# Your Code Here
orders_df = pd.DataFrame(orders)

print("Orders DataFrame:")
print(orders_df)

# Expected Output:
# Orders DataFrame:
#    id  user_id  price
# 0   1        1   1000
# 1   2        2    500
# 2   3        1    200

# Section 2: DataFrame Merging
'''
Merge the users_df and orders_df DataFrames based on user_id and id.
1. Declare a variable "merged_df" to store the result of the merge operation.
2. Use the merge() function from pandas to merge the two DataFrames.
   Merge users_df (left) with orders_df (right) where users_df["id"] matches
   orders_df["user_id"].
'''

# Your Code Here
# left_on / right_on because the key columns have different names;
# both tables also have an "id" column, so pandas adds suffixes -> id_x (user) and id_y (order)
merged_df = pd.merge(users_df, orders_df, left_on="id", right_on="user_id")

print("Merged DataFrame:")
print(merged_df)

# Expected Output:
# Merged DataFrame:
#    id_x   name  id_y  user_id  price
# 0     1  Alice     1        1   1000
# 1     1  Alice     3        1    200
# 2     2    Bob     2        2    500

# Section 3: DataFrame Grouping & Sorting
'''
Group the merged_df DataFrame by "name" and calculate the total price and
order count for each user. Use the groupby() and agg() functions from pandas
and sort the result by "total_price" in descending order.

The output columns must be named exactly:
  - "total_price"  : sum of the price column
  - "order_count"  : number of orders per user

Declare a variable "grouped_sorted_df" to store the result, with "name" as
the index.
'''

# Your Code Here
grouped_sorted_df = (
    merged_df.groupby("name")                    # one group per user name (becomes the index)
    .agg(
        total_price=("price", "sum"),            # named aggregation: new_col=(source_col, func)
        order_count=("id_y", "count"),           # count order ids in each group
    )
    .sort_values("total_price", ascending=False) # highest spender first
)

print("Grouped and Sorted DataFrame:")
print(grouped_sorted_df)

# Expected Output:
# Grouped and Sorted DataFrame:
#           total_price  order_count
# name
# Alice            1200            2
# Bob               500            1

# Section 4: DataFrame Indexing
'''
Index the grouped_sorted_df DataFrame to get the row with the highest total_price.
Declare a variable "highest_total_price_user" to store the Series for the user with the highest
total price from the grouped_sorted_df DataFrame.
The Series index should be the user's name (i.e., highest_total_price_user.name == "Alice").
'''

# Your Code Here
# .iloc[0] = first row by position; a single row comes back as a Series named by its index ("Alice")
highest_total_price_user = grouped_sorted_df.iloc[0]

print("Highest Total Price User:")
print(highest_total_price_user)

# Expected Output:
# Highest Total Price User:
# total_price    1200
# order_count       2
# Name: Alice, dtype: int64
