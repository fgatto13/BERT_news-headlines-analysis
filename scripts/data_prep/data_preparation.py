import pandas as pd

base_path="datasets/raw"
# Paths to your CSVs
nyt_file = f"{base_path}/nyt_archive_raw.csv"
wp_file = f"{base_path}/wp_archive_raw.csv"
wsj_file = f"{base_path}/wsj_archive_raw.csv"

# Load datasets
nyt_df = pd.read_csv(nyt_file)
wp_df = pd.read_csv(wp_file)
wsj_df = pd.read_csv(wsj_file)

# ----------------------------
# 1. Define categories to drop
# ----------------------------
keep_categories = ["us", "world", "opinion","opinions"]


# ----------------------------
# 2. Normalize section/type
# ----------------------------
def normalize_type(row):
    outlet = row['outlet']
    type_val = str(row['type']).lower()
    
    # NYT rules
    if outlet == "NYT":
        if type_val.startswith("world"):
            return "world"
        elif type_val.startswith("us") or type_val.startswith("u.s."):
            return "us"
        elif type_val.startswith("new york"):
            return "us"
        else:
            return type_val

    # WP rules
    elif outlet == "WP":
        if type_val in ["national-security", "politics", "dc-md-va", "us-news"]:
            return "us"
        elif type_val.startswith("world"):
            return "world"
        else:
            return type_val

    # WSJ rules
    elif outlet == "WSJ":
        if type_val in ["politics", "us-news"]:
            return "us"
        elif type_val.startswith("world"):
            return "world"
        elif type_val == "arts-culture":
            return "arts"
        else:
            return type_val

    else:
        return type_val

# Apply normalization
for df in [nyt_df, wp_df, wsj_df]:
    # Normalize type
    df['type'] = df.apply(normalize_type, axis=1)
    # Clean headlines
    df['headline'] = df['headline'].astype(str).str.strip().str.strip('"').str.strip("'")
    # Drop empty headlines
    df.drop(df[df['headline'] == ""].index, inplace=True)
    # Drop placeholder IDs
    df.drop(df[df['Id'] == 1].index, inplace=True)
    # Keep only relevant categories in-place
    df.drop(df[~df['type'].isin(keep_categories)].index, inplace=True)

# ----------------------------
# 3. Concatenate all datasets
# ----------------------------
final_df = pd.concat([nyt_df, wp_df, wsj_df], ignore_index=True)

# ----------------------------
# 4. Recreate sequential Id
# ----------------------------
# Drop existing Id column if present
if 'Id' in final_df.columns:
    final_df = final_df.drop(columns=['Id'])

# Recreate sequential Id
final_df.insert(0, 'Id', range(1, len(final_df) + 1))

# ----------------------------
# 5. Save final CSV
# ----------------------------
final_df.to_csv("datasets/all_headlines_december.csv", index=False)

print(f"Final dataset created with {len(final_df)} rows.")