#Import dependencies
import pandas as pd

# read in df from csv
enzymes = pd.read_csv('../data/enzymes.csv')
print(f"Number of enzymes before filtering: {len(enzymes)}")

# Create new column for sequence length
enzymes['seq_length'] = enzymes['sequence'].str.len()
# Remove sequences less than 50 AAA
enzymes = enzymes[enzymes['seq_length'] > 50]
# Remove duplicate sequences
enzymes = enzymes.drop_duplicates(subset='sequence', keep='first')
# Remove non-canonical amino acids from sequences
enzymes = enzymes[~enzymes['sequence'].str.contains('[BOUXZJ]', na=False)]
print(f"Number of enzymes after filtering: {len(enzymes)}")

enzymes.to_csv('../data/enzymes_filtered.csv', index=False)