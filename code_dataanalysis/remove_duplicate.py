import pandas as pd

# Step 1: Read the CSV file with the correct encoding
unique_file_path = '/mnt/data/cleaned_NotSecure.csv'  # Path to the uploaded CSV file
unique_data = pd.read_csv(unique_file_path, encoding='latin1')

# Step 2: Drop duplicate rows based on both 'Source' and 'Destination' columns
unique_data_cleaned = unique_data.drop_duplicates()

# Step 3: Save the cleaned data with unique values to a new CSV file
output_file_path_unique_cleaned = '/mnt/data/cleaned_unique_source_destination.csv'
unique_data_cleaned.to_csv(output_file_path_unique_cleaned, index=False)

# Step 4: Provide the file path for the cleaned file
print(f"Cleaned data with unique values saved to: {output_file_path_unique_cleaned}")
