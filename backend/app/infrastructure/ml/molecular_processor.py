"""Molecular processing using RDKit."""

from typing import Optional, Tuple
import numpy as np

from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors, rdMolDescriptors

from ...domain.value_objects.molecular_features import MolecularFeatures


class MolecularProcessor:
    """
    Processes molecules using RDKit to extract features for ML prediction.
    """
    
    def __init__(self, fingerprint_bits: int = 2048, fingerprint_radius: int = 2):
        """
        Initialize the molecular processor.
        
        Args:
            fingerprint_bits: Number of bits in Morgan fingerprint
            fingerprint_radius: Radius for Morgan fingerprint computation
        """
        self.fingerprint_bits = fingerprint_bits
        self.fingerprint_radius = fingerprint_radius
    
    def validate_smiles(self, smiles: str) -> bool:
        """Check if SMILES string is valid."""
        mol = Chem.MolFromSmiles(smiles)
        return mol is not None
    
    def get_molecule_info(self, smiles: str) -> Optional[dict]:
        """
        Get basic molecule information from SMILES.
        
        Returns:
            Dictionary with name, formula, weight, or None if invalid
        """
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            return None
        
        return {
            "formula": rdMolDescriptors.CalcMolFormula(mol),
            "molecular_weight": round(Descriptors.ExactMolWt(mol), 2),
            "num_atoms": mol.GetNumAtoms(),
            "num_heavy_atoms": mol.GetNumHeavyAtoms(),
        }
    
    def extract_features(self, smiles: str) -> Optional[MolecularFeatures]:
        """
        Extract molecular features from SMILES for ML prediction.
        
        Args:
            smiles: SMILES notation string
            
        Returns:
            MolecularFeatures object or None if invalid SMILES
        """
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            return None
        
        # Compute Morgan fingerprint
        fingerprint = AllChem.GetMorganFingerprintAsBitVect(
            mol, 
            self.fingerprint_radius, 
            nBits=self.fingerprint_bits
        )
        fp_array = np.zeros(self.fingerprint_bits, dtype=np.int8)
        for bit in fingerprint.GetOnBits():
            fp_array[bit] = 1
        
        # Compute physicochemical descriptors
        try:
            features = MolecularFeatures(
                fingerprint=tuple(fp_array.tolist()),
                molecular_weight=Descriptors.ExactMolWt(mol),
                logp=Descriptors.MolLogP(mol),
                num_h_donors=rdMolDescriptors.CalcNumHBD(mol),
                num_h_acceptors=rdMolDescriptors.CalcNumHBA(mol),
                num_rotatable_bonds=rdMolDescriptors.CalcNumRotatableBonds(mol),
                tpsa=rdMolDescriptors.CalcTPSA(mol),
                num_aromatic_rings=rdMolDescriptors.CalcNumAromaticRings(mol),
                num_heavy_atoms=mol.GetNumHeavyAtoms(),
            )
            return features
        except Exception as e:
            print(f"Error computing features: {e}")
            return None
    
    def smiles_to_fingerprint(self, smiles: str) -> Optional[np.ndarray]:
        """
        Convert SMILES to Morgan fingerprint array.
        
        Args:
            smiles: SMILES notation string
            
        Returns:
            Numpy array of fingerprint bits or None if invalid
        """
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            return None
        
        fingerprint = AllChem.GetMorganFingerprintAsBitVect(
            mol, 
            self.fingerprint_radius, 
            nBits=self.fingerprint_bits
        )
        fp_array = np.zeros(self.fingerprint_bits, dtype=np.float32)
        for bit in fingerprint.GetOnBits():
            fp_array[bit] = 1.0
        
        return fp_array



