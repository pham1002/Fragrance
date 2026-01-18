"""Molecule entity representing a chemical compound."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Molecule:
    """
    Domain entity representing a molecule.
    
    Attributes:
        smiles: SMILES notation string
        name: Common or IUPAC name (optional)
        molecular_weight: Molecular weight in g/mol (optional)
        formula: Molecular formula like C6H12O6 (optional)
    """
    smiles: str
    name: Optional[str] = None
    molecular_weight: Optional[float] = None
    formula: Optional[str] = None
    
    def __post_init__(self):
        if not self.smiles or not self.smiles.strip():
            raise ValueError("SMILES notation cannot be empty")
        self.smiles = self.smiles.strip()
    
    def __hash__(self):
        return hash(self.smiles)
    
    def __eq__(self, other):
        if not isinstance(other, Molecule):
            return False
        return self.smiles == other.smiles



