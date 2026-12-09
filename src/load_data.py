# Import depdendencies
import gzip
from urllib.request import urlopen
from pathlib import Path
import pandas as pd
from Bio import SeqIO

def load_gzip(url, output_path_gz):

    # check data folder exists, if not create it
    Path("../data").mkdir(parents=True, exist_ok=True)
    
    handle = urlopen(url)
    with open(output_path_gz, 'wb') as f:
        f.write(handle.read())

    handle = gzip.open(output_path_gz)
    with open(output_path_gz.replace('.gz', ''), 'wb') as f:
        for line in handle:
            f.write(line)

    return None


# Define URLs as the raw csv files are too large to be stored in the repo
pdb_data_url = "https://files.wwpdb.org/pub/pdb/derived_data/pdb_seqres.txt.gz"
sifts_data_url = "https://ftp.ebi.ac.uk/pub/databases/msd/sifts/flatfiles/tsv/pdb_chain_enzyme.tsv.gz"


load_gzip(pdb_data_url, '../data/pdb.txt.gz')
load_gzip(sifts_data_url, '../data/sifts.tsv.gz')

# read in SIFTS dataset
ec = pd.read_csv(
    "../data/sifts.tsv", sep="\t", skiprows=1,
    usecols=["PDB", "CHAIN", "EC_NUMBER"],
)

# Format enzyme classification df
ec["id"] = ec["PDB"].str.lower() + "_" + ec["CHAIN"] # Create matching ID for PDBs with a chain
ec = ec[ec["EC_NUMBER"].notna() & (ec["EC_NUMBER"] != "?")] # filter for rows with no EC number
id_to_ec = ec.drop_duplicates("id").set_index("id")["EC_NUMBER"].to_dict() # Create a dictionary mapping PDB IDs to EC numbers

rows = []
# Read in PDB dataset and filter for proteins with EC numbers
with open("../data/pdb.txt") as handle:
    for record in SeqIO.parse(handle, "fasta"):
        label = id_to_ec.get(record.id)
        if label is not None and "mol:protein" in record.description:
            rows.append({
                "id": record.id,
                "description": record.description,
                "sequence": str(record.seq),
                "label": label[0], # We only want the first EC number
            })

enzyme_df = pd.DataFrame(rows)

# save to pickle for easy loading later
enzyme_df.to_pickle("../data/enzymes.pkl")
