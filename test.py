import pandas as pd

# Load your CSV file
file_path = '/home/user/IIUC_CSE/CODES/Software Development/python/wc-product-export-29-11-2024-1732884310072.csv'  # Replace with the actual path to your file
product_data = pd.read_csv(file_path)

# Define a function to categorize products and assign specific tags based on keywords
def categorize_and_tag(row):
    # Concatenate relevant product details for analysis
    details = ' '.join([str(row[col]) for col in row.index if pd.notna(row[col])]).lower()
    
    # Define category and primary single-word tags
    if "toothpaste" in details:
        category = "Oral Care"
        tags = "toothpaste"
    elif "mouthwash" in details:
        category = "Oral Care"
        tags = "mouthwash"
    elif "Floss" in details or "floss" in details:
        category = "Oral Care"
        tags = "Floss"
    elif "Fluoride" in details or "fluoride" in details or "rinse" in details or "Rinse" in details:
        category = "Oral Care"
        tags = "Rinse"
   
           
    elif "toothbrush" in details:
        category = "Oral Care"
        tags = "toothbrush"
    elif "lip balm" in details or "chapstick" in details:
        category = "Lip Care"
        tags = "lip balm"
    elif "hair" in details and ("shampoo" in details or "conditioner" in details):
        category = "Hair Care"
        tags = "shampoo" if "shampoo" in details else "conditioner"
    elif "gaming" in details or "nintendo" in details or "switch" in details:
        category = "Gaming Accessories"
        tags = "gaming"
    elif "mouse" in details:
        category = "Computer Accessories"
        tags = "mouse"
    elif "keyboard" in details:
        category = "Computer Accessories"
        tags = "keyboard"
    elif "skincare" in details or "moisturizer" in details:
        category = "Skincare"
        tags = "skincare" if "skincare" in details else "moisturizer"
    elif "whitening" in details or "strips" in details:
        category = "Teeth Whitening"
        tags = "whitening strips"
    elif "underwear" in details:
        category = "Personal Care"
        tags = "underwear"
        
    elif "Colgate" in details or "colgate" in details and "TOOTH_CLEANING_AGENT" in details:
        category = "Oral Care"
        tags = "toothpaste"
        
    elif "electronics" in details or "charger" in details or "tablet" in details:
        category = "Electronics"
        tags = "charger" if "charger" in details else "tablet"
    elif "foundation" in details or "makeup" in details:
        category = "Makeup"
        tags = "foundation" if "foundation" in details else "makeup"
    else:
        # Additional fallback for unclassified products with specific tags
        if "health" in details or "supplement" in details:
            category = "Health Supplements"
            tags = "supplement"
        elif "book" in details or "reading" in details:
            category = "Books & Literature"
            tags = "book"
        else:
            category = "Miscellaneous"
            tags = "accessory"

    return category, tags

# Apply the function to each row in the dataset
product_data[['Categories', 'Tags']] = product_data.apply(categorize_and_tag, axis=1, result_type="expand")

# Save the updated data to a new CSV file
output_path = 'updated_product_data_with_single_word_tags.csv'  # Define your output path here
product_data.to_csv(output_path, index=False)

print("Categories and Tags updated and saved to", output_path)
