"""Application service for fragrance prediction use cases."""

from typing import List, Optional

from ...domain.services.fragrance_predictor import FragrancePredictorInterface
from ...domain.value_objects.prediction_result import PredictionResult
from ...infrastructure.ml.odor_predictor import OdorPredictor


class FragranceService:
    """
    Application service that orchestrates fragrance prediction use cases.
    
    This service acts as the interface between the API layer and the
    domain/infrastructure layers, implementing the use cases.
    """
    
    def __init__(self):
        self._predictor = OdorPredictor()
    
    def predict_smell(self, smiles: str) -> Optional[PredictionResult]:
        """
        Predict smell characteristics from a molecule's SMILES notation.
        
        Use Case: User provides a molecule formula and wants to know its smell.
        
        Args:
            smiles: SMILES notation string of the molecule
            
        Returns:
            PredictionResult with predictions and description, or None if invalid
        """
        return self._predictor.get_prediction_result(smiles)
    
    def search_molecules_by_smell(
        self, 
        odor_categories: List[str],
        limit: int = 10
    ) -> List[dict]:
        """
        Search for molecules that match given smell characteristics.
        
        Use Case: User describes a smell and wants molecules that match.
        
        Args:
            odor_categories: List of odor category names to match
            limit: Maximum number of results
            
        Returns:
            List of matching molecule dictionaries with SMILES and metadata
        """
        return self._predictor.search_by_odor(odor_categories, limit)
    
    def validate_molecule(self, smiles: str) -> dict:
        """
        Validate a SMILES string and return molecule info if valid.
        
        Use Case: Validate user input before prediction.
        
        Args:
            smiles: SMILES notation string to validate
            
        Returns:
            Dictionary with validation result and molecule info
        """
        mol_info = self._predictor.processor.get_molecule_info(smiles)
        if mol_info is None:
            return {
                "valid": False,
                "error": "Invalid SMILES notation. Please check the molecular formula."
            }
        return {
            "valid": True,
            **mol_info
        }
    
    def get_available_odor_categories(self) -> List[str]:
        """
        Get list of all available odor categories.
        
        Returns:
            List of odor category names
        """
        from ...domain.entities.fragrance import OdorCategory
        return [cat.value for cat in OdorCategory]



