"""Value object for prediction results."""

from dataclasses import dataclass, field
from typing import Dict, List
from datetime import datetime

from ..entities.fragrance import OdorCategory


@dataclass(frozen=True)
class PredictionResult:
    """
    Immutable value object representing a complete prediction result.
    
    Attributes:
        smiles: Input SMILES notation
        predictions: Odor category confidence scores
        description: Generated text description
        top_categories: Top predicted categories
        timestamp: When the prediction was made
    """
    smiles: str
    predictions: Dict[str, float]  # category name -> confidence
    description: str
    top_categories: List[str]
    molecule_name: str = ""
    molecular_formula: str = ""
    molecular_weight: float = 0.0
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    
    def to_dict(self) -> dict:
        """Convert to dictionary for API responses."""
        return {
            "smiles": self.smiles,
            "molecule_name": self.molecule_name,
            "molecular_formula": self.molecular_formula,
            "molecular_weight": self.molecular_weight,
            "predictions": self.predictions,
            "description": self.description,
            "top_categories": self.top_categories,
            "timestamp": self.timestamp,
        }



