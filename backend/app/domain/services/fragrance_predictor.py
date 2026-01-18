"""Abstract interface for fragrance prediction service."""

from abc import ABC, abstractmethod
from typing import List, Optional

from ..entities.molecule import Molecule
from ..entities.fragrance import Fragrance
from ..value_objects.prediction_result import PredictionResult


class FragrancePredictorInterface(ABC):
    """
    Abstract interface for fragrance prediction.
    
    This interface defines the contract that any fragrance prediction
    implementation must follow, enabling dependency inversion.
    """
    
    @abstractmethod
    def predict_from_smiles(self, smiles: str) -> PredictionResult:
        """
        Predict fragrance characteristics from a SMILES notation.
        
        Args:
            smiles: SMILES notation string of the molecule
            
        Returns:
            PredictionResult with odor predictions and description
        """
        pass
    
    @abstractmethod
    def search_by_odor(
        self, 
        odor_categories: List[str], 
        limit: int = 10
    ) -> List[dict]:
        """
        Search for molecules matching given odor categories.
        
        Args:
            odor_categories: List of odor category names to match
            limit: Maximum number of results to return
            
        Returns:
            List of molecule dictionaries with SMILES and metadata
        """
        pass
    
    @abstractmethod
    def validate_smiles(self, smiles: str) -> bool:
        """
        Validate if a SMILES string is chemically valid.
        
        Args:
            smiles: SMILES notation string to validate
            
        Returns:
            True if valid, False otherwise
        """
        pass



