import pandas as pd

# Step 1: Read the CSV file with the correct encoding
not_secure_file_path = '/mnt/data/cleaned_unique_NotSecure.csv'  # Path to the uploaded CSV file
not_secure_data = pd.read_csv(not_secure_file_path, encoding='latin1')

# Step 2: Extract the unique router names from the 'Source' column (assuming router names are stored in the 'Source' column)
unique_routers = not_secure_data['Source'].unique()

# Step 3: Create a new DataFrame with the unique router names in a column named 'not-secure-router'
unique_routers_df = pd.DataFrame(unique_routers, columns=['not-secure-router'])

# Step 4: Save the new DataFrame to a CSV file
output_file_path_unique_routers = '/mnt/data/not_secure_routers.csv'
unique_routers_df.to_csv(output_file_path_unique_routers, index=False)

# Step 5: Provide the file path for the cleaned file
print(f"Unique router names saved to: {output_file_path_unique_routers}")
