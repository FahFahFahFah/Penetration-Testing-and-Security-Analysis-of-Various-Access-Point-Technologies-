import matplotlib.pyplot as plt
import pandas as pd

# Data Preparation based on the provided data insights
# Visual 1: Secure vs. Non-Secure Routers by Manufacturer (Bar Chart)
manufacturer_data = {
    "Manufacturer": ["Apple", "Aruba", "TP-Link", "Netgear", "Cisco", "Ubiquiti", "Others"],
    "Secure": [4, 20, 9, 2, 3, 7, 15],
    "Non-Secure": [1, 0, 5, 3, 3, 3, 10]
}
manufacturer_df = pd.DataFrame(manufacturer_data)

# Plotting Visual 1
plt.figure(figsize=(10, 6))
plt.bar(manufacturer_df['Manufacturer'], manufacturer_df['Secure'], label='Secure', color='blue', alpha=0.7)
plt.bar(manufacturer_df['Manufacturer'], manufacturer_df['Non-Secure'], label='Non-Secure', bottom=manufacturer_df['Secure'], color='red', alpha=0.7)
plt.title("Secure vs. Non-Secure Routers by Manufacturer")
plt.xlabel("Manufacturer")
plt.ylabel("Number of Routers")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Visual 2: Proportion of Secure Routers by Manufacturer (Pie Chart)
secure_counts = manufacturer_df['Secure'].sum()
non_secure_counts = manufacturer_df['Non-Secure'].sum()

plt.figure(figsize=(8, 6))
plt.pie([secure_counts, non_secure_counts], labels=['Secure', 'Non-Secure'], autopct='%1.1f%%', colors=['blue', 'red'], startangle=140)
plt.title("Proportion of Secure Routers by Manufacturer")
plt.show()

# Visual 3: Secure vs. Non-Secure Router Distribution by Location (Stacked Bar Chart)
location_data = {
    "Location": ["Sydney CBD", "Haymarket", "Inner West", "Northern Sydney", "North Sydney", "Chatswood", "Darlinghurst", "Surry Hills"],
    "Secure": [33, 5, 9, 8, 5, 16, 15, 3],
    "Non-Secure": [12, 2, 2, 1, 3, 11, 9, 5]
}
location_df = pd.DataFrame(location_data)

# Plotting Visual 3
plt.figure(figsize=(10, 6))
plt.bar(location_df['Location'], location_df['Secure'], label='Secure', color='green', alpha=0.7)
plt.bar(location_df['Location'], location_df['Non-Secure'], label='Non-Secure', bottom=location_df['Secure'], color='orange', alpha=0.7)
plt.title("Secure vs. Non-Secure Router Distribution by Location in Sydney")
plt.xlabel("Location")
plt.ylabel("Number of Routers")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
