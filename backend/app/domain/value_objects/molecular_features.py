"""Value object for molecular features used in prediction."""

from dataclasses import dataclass
from typing import List
import numpy as np


@dataclass(frozen=True)
class MolecularFeatures:
    """
    Immutable value object containing computed molecular features.
    
    These features are derived from the molecular structure and used
    for odor prediction by the ML model.
    """
    # Morgan fingerprint bits (2048-dimensional by default)
    fingerprint: tuple  # Immutable tuple of bits
    
    # Physicochemical descriptors
    molecular_weight: float
    logp: float  # Partition coefficient
    num_h_donors: int
    num_h_acceptors: int
    num_rotatable_bonds: int
    tpsa: float  # Topological polar surface area
    num_aromatic_rings: int
    num_heavy_atoms: int
    
    def to_feature_vector(self) -> np.ndarray:
        """Convert to numpy array for ML model input."""
        # Combine fingerprint with physicochemical features
        physchem = np.array([
            self.molecular_weight / 500,  # Normalize
            (self.logp + 5) / 15,  # Normalize roughly to 0-1
            self.num_h_donors / 10,
            self.num_h_acceptors / 10,
            self.num_rotatable_bonds / 15,
            self.tpsa / 200,
            self.num_aromatic_rings / 5,
            self.num_heavy_atoms / 50,
        ])
        return np.concatenate([np.array(self.fingerprint), physchem])
    
    @property
    def fingerprint_array(self) -> np.ndarray:
        """Get fingerprint as numpy array."""
        return np.array(self.fingerprint)



