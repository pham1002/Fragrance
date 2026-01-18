"""Pydantic schemas for API request/response validation."""

from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class SmilesPredictionRequest(BaseModel):
    """Request schema for smell prediction from SMILES."""
    smiles: str = Field(
        ..., 
        description="SMILES notation of the molecule",
        examples=["CCO", "CC(C)=CCCC(C)=CCO"]
    )


class OdorSearchRequest(BaseModel):
    """Request schema for molecule search by odor."""
    odor_categories: List[str] = Field(
        ...,
        description="List of odor categories to match",
        examples=[["floral", "sweet"], ["citrus", "fresh"]]
    )
    limit: int = Field(
        default=10,
        ge=1,
        le=50,
        description="Maximum number of results"
    )


class ValidationRequest(BaseModel):
    """Request schema for SMILES validation."""
    smiles: str = Field(..., description="SMILES notation to validate")


class PredictionResponse(BaseModel):
    """Response schema for smell prediction."""
    success: bool
    smiles: str
    molecule_name: Optional[str] = None
    molecular_formula: Optional[str] = None
    molecular_weight: Optional[float] = None
    predictions: Dict[str, float] = Field(
        default_factory=dict,
        description="Odor category predictions with confidence scores (0-1)"
    )
    description: str = Field(
        default="",
        description="Natural language description of the scent"
    )
    top_categories: List[str] = Field(
        default_factory=list,
        description="Top predicted odor categories"
    )
    timestamp: Optional[str] = None
    error: Optional[str] = None


class MoleculeResult(BaseModel):
    """Schema for a molecule in search results."""
    smiles: str
    name: str
    odors: List[str]
    description: str
    match_score: float = Field(
        description="How well this molecule matches the query (0-1)"
    )


class OdorSearchResponse(BaseModel):
    """Response schema for molecule search by odor."""
    success: bool
    query: List[str]
    results: List[MoleculeResult]
    total_results: int
    error: Optional[str] = None


class ValidationResponse(BaseModel):
    """Response schema for SMILES validation."""
    valid: bool
    formula: Optional[str] = None
    molecular_weight: Optional[float] = None
    num_atoms: Optional[int] = None
    error: Optional[str] = None


class OdorCategoriesResponse(BaseModel):
    """Response schema for available odor categories."""
    categories: List[str]



