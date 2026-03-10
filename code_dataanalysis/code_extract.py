import pandas as pd

# Step 1: Read the CSV file with the correct encoding
new_uploaded_file_path_2 = '/mnt/data/not_secure.csv'  # Path to the uploaded CSV file
new_data_structured = pd.read_csv(new_uploaded_file_path_2, encoding='latin1')

# Step 2: Extract the Source and Destination columns
source_destination_cleaned = new_data_structured[['Source', 'Destination']]

# Step 3: Save the cleaned data to a new CSV file
output_file_path_cleaned = '/mnt/data/cleaned_source_destination_structured.csv'
source_destination_cleaned.to_csv(output_file_path_cleaned, index=False)

# Step 4: Provide the file path for the cleaned file
print(f"Extracted data saved to: {output_file_path_cleaned}")
