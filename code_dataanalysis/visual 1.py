import matplotlib.pyplot as plt

# Visual Comparison of Key Differences
fig, axes = plt.subplots(3, 2, figsize=(15, 15))

# Plotting the number of unique 'Source' addresses
axes[0, 0].bar(['Secure Dataset', 'Not Secure Dataset'], [data['Source'].nunique(), not_secure_data['Source'].nunique()])
axes[0, 0].set_title('Number of Unique Source Addresses')

# Plotting 'Key Length' mean values comparison
axes[0, 1].bar(['Secure Dataset', 'Not Secure Dataset'], [data['Key Length'].mean(), not_secure_data['Key Length'].mean()])
axes[0, 1].set_title('Mean Key Length')

# Plotting 'WPA Key Nonce' unique values
axes[1, 0].bar(['Secure Dataset', 'Not Secure Dataset'], [data['WPA Key Nonce'].nunique(), not_secure_data['WPA Key Nonce'].nunique()])
axes[1, 0].set_title('Unique WPA Key Nonces')

# Plotting 'Replay Counter' mean values comparison
axes[1, 1].bar(['Secure Dataset', 'Not Secure Dataset'], [data['Replay Counter'].mean(), not_secure_data['Replay Counter'].mean()])
axes[1, 1].set_title('Mean Replay Counter')

# Plotting unique 'Block Ack Parameters' comparison
axes[2, 0].bar(['Secure Dataset', 'Not Secure Dataset'], [data['Block Ack Parameters'].nunique(), not_secure_data['Block Ack Parameters'].nunique()])
axes[2, 0].set_title('Unique Block Ack Parameters')

# Plotting 'Encrypted Key Data' - Count of 'Not set'
not_set_secure = data['Encrypted Key Data'].value_counts().get('Not set', 0)
not_set_not_secure = not_secure_data['Encrypted Key Data'].value_counts().get('Not set', 0)
axes[2, 1].bar(['Secure Dataset', 'Not Secure Dataset'], [not_set_secure, not_set_not_secure])
axes[2, 1].set_title('Count of "Not set" in Encrypted Key Data')

# Adjust layout for better visualization
plt.tight_layout()
plt.show()



import seaborn as sns
import numpy as np

# Creating visualizations based on the user's request

# Visualization 1: Heatmap for Correlation between Key Parameters
# Selecting numeric columns for correlation analysis
numeric_columns = ['Key Length', 'Replay Counter', 'WPA Key Data Length']
secure_corr = data[numeric_columns].corr()
not_secure_corr = not_secure_data[numeric_columns].corr()

# Plotting the correlation heatmap for secure and not secure datasets
plt.figure(figsize=(12, 6))
plt.suptitle("Correlation Heatmap of Key Parameters")

plt.subplot(1, 2, 1)
sns.heatmap(secure_corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Secure Dataset")

plt.subplot(1, 2, 2)
sns.heatmap(not_secure_corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Not Secure Dataset")

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()

# Visualization 2: Box Plot for Key Length Distributions
plt.figure(figsize=(10, 6))
sns.boxplot(data=[data['Key Length'], not_secure_data['Key Length']], palette="Set2")
plt.title("Key Length Distributions in Secure and Not Secure Datasets")
plt.xticks([0, 1], ['Secure Dataset', 'Not Secure Dataset'])
plt.ylabel("Key Length (Bytes)")
plt.show()

# Visualization 3: Histogram of Replay Counter Variability
plt.figure(figsize=(10, 6))
plt.hist(data['Replay Counter'], bins=30, alpha=0.7, label='Secure Dataset', color='blue', edgecolor='black')
plt.hist(not_secure_data['Replay Counter'], bins=30, alpha=0.7, label='Not Secure Dataset', color='red', edgecolor='black')
plt.title("Histogram of Replay Counter Variability")
plt.xlabel("Replay Counter Value")
plt.ylabel("Frequency")
plt.legend(loc='upper right')
plt.show()

# Visualization 4: Bar Chart for Unique PMKID Values Count
unique_pmkid_secure = data['PMKID'].nunique()
unique_pmkid_not_secure = not_secure_data['PMKID'].nunique()

plt.figure(figsize=(10, 6))
plt.bar(['Secure Dataset', 'Not Secure Dataset'], [unique_pmkid_secure, unique_pmkid_not_secure], color=['green', 'orange'])
plt.title("Unique PMKID Values Count")
plt.ylabel("Number of Unique PMKID Values")
plt.show()
