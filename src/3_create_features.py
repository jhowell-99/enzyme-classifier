#Import dependencies
import pandas as pd
from Bio.SeqUtils.ProtParam import ProteinAnalysis
import re

def get_residue_fractions(seq):
    analysis = ProteinAnalysis(seq)
    aa_fracs = analysis.amino_acids_percent
    
    return pd.Series({
        'polar_uncharged_frac': sum(aa_fracs.get(aa, 0) for aa in polar_uncharged_residues),
        'positive_charged_frac': sum(aa_fracs.get(aa, 0) for aa in positive_charged_residues),
        'negative_charged_frac': sum(aa_fracs.get(aa, 0) for aa in negative_charged_residues)
    })

hydrophobic_residues = ['A', 'V', 'I', 'L', 'M', 'F', 'Y', 'W']
polar_uncharged_residues = ['S', 'T', 'N', 'Q']
positive_charged_residues = ['K', 'R', 'H']
negative_charged_residues = ['D', 'E']

# read in df from csv
enzymes = pd.read_csv('../data/enzymes_filtered.csv')

# Create features using Biopython's ProteinAnalysis
enzymes['molecular_weight'] = enzymes['sequence'].apply(lambda seq: sum([ProteinAnalysis(seq).molecular_weight() for seq in [seq]]))
enzymes['isoelectric_point'] = enzymes['sequence'].apply(lambda seq: sum([ProteinAnalysis(seq).isoelectric_point() for seq in [seq]]))
enzymes['aromaticity'] = enzymes['sequence'].apply(lambda seq: sum([ProteinAnalysis(seq).aromaticity() for seq in [seq]]))
enzymes['hydrophobicity'] = enzymes['sequence'].apply(lambda seq: sum([ProteinAnalysis(seq).gravy() for seq in [seq]]))
enzymes[['helix_frac', 'turn_frac', 'sheet_frac']] = enzymes['sequence'].apply(lambda seq: pd.Series(ProteinAnalysis(seq).secondary_structure_fraction()))

enzymes[['polar_uncharged_frac', 'positive_charged_frac', 'negative_charged_frac']] = (
    enzymes['sequence'].apply(get_residue_fractions)
)

# Common enzyme motifs
walker_motif = r'G\w{4}GK[ST]'
hydrophobic_class = '[' + ''.join(hydrophobic_residues) + ']'
walker_b_motif = hydrophobic_class + r'{4}D[ED]'              
rossman_motif = r'G\wG\w{2}[GA]'

motifs = {
            'walker_a': walker_motif,
            'walker_b': walker_b_motif,
            'rossman' : rossman_motif
        }

# if motif is present in sequence, 1, else 0
for motif in motifs:
    enzymes[motif] = enzymes['sequence'].apply(lambda seq: 1 if re.search(motifs[motif], seq) else 0)

enzymes.to_csv('../data/enzymes_features.csv', index=False)