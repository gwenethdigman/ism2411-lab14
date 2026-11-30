# Lab 14 Self-Assessment
#
# 1. The most ambiguous cleaning decision is deciding whether to drop
#    or fill missing values. I would want to know why the data is
#    missing and whether filling it could produce misleading results.
#
# 2. My comments explain why I removed missing order IDs and dates,
#    why I filled missing numeric values, and why I removed quantity
#    placeholders while keeping customer returns.
#
# 3. The most surprising finding was that some quantities were 9999.
#    These incorrect values significantly increased the average
#    quantity sold and made the dataset misleading.


# Data Quality Observations:
# 1. Order ID has 31 missing values out of 4800 rows (about 0.65%).
# 2. Customer ID has 362 missing values (about 7.54%).
# 3. Unit Price is stored as text instead of float because
#    its values contain dollar signs and commas.


# Exercise 1: Inspect
import pandas as pd

# Load the csv file
df = pd.read_csv('data/messy_sales.csv')

# Display column info and data types & # of missing values in each column
print(df.info())
print(df.isnull().sum())

# Exercise 2: Standardize column names

# Convert lowercase & replace spaces with underscores
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# Print updated column names
print(df.columns.tolist())

# Exercise 3: Handle missing values

# Display rows & columns before cleaning
print("Before cleaning:", df.shape)

# Remove rows missing order ID or order data.
# For identifying and tracking sales.
df = df.dropna(subset=['order_id', 'order_date'])

# Fill missing numeric values with the column average
# This keep rows with usable sale information
for col in df.select_dtypes(include='number').columns:
    df[col] = df[col].fillna(df[col].mean())

# Display the number of rows and columns after cleaning
print("After cleaning:", df.shape)

# Check how many missing values remain
print(df.isnull().sum())

# Exercise 4: Fix Types

# Converting order_date to datetime format &
# Invalid dates will become NaT
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

# number of dates became NaT
print(df['order_date'].isnull().sum())

# Remove dollar signs & commas from unit_price, 
# Then convert the values to float
df['unit_price'] = (
    df['unit_price']
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
   .astype(float)
)

# Convert the quantity_sold to integer
df['quantity_sold'] = df['quantity_sold'].astype(int)

# Calculate revenue
df['revenue'] = (
    df['unit_price'] * df['quantity_sold']
).round(2)

# Display updated data types
print(df.dtypes)

# Exercise 5: Check duplicates

# Count # of duplicate rows
print(df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Display updated # of rows & columns
print("Shape after removing duplicates:", df.shape)

#  Exercise 6: Describe

# Display stats of cleaned dataset
print(df.describe())

# Suspicious stat 1:
# A quantity_sold value of 9999 is unusually high.
# This is likely a placeholder entered by mistake, not a real sale.

# Suspicious stat 2:
# Some revenue values are negative.
# These likely represent customer returns or refunds.
# We should keep them because they are legitimate transactions.

# Remove rows where quantity_sold is 9999
# These values are placeholders, not actual sales.
df = df[df['quantity_sold'] != 9999]

# Check the shape after removing incorrect rows
print("Shape after removing incorrect rows:", df.shape)

# Display the updated stat
print(df.describe())

# Exercise 7: Save

# Save cleaned data
df.to_csv('data/clean_sales.csv', index=False)

# Reload cleaned data
clean_df = pd.read_csv('data/clean_sales.csv')

# Check data types
print("Before parsing dates:")
clean_df.info()

# Reload again with dates converted
clean_df = pd.read_csv(
    'data/clean_sales.csv',
    parse_dates=['order_date']
)

# Check data types again
print("After parsing dates:")
clean_df.info()

# Check final shape
print("Final shape:", clean_df.shape)