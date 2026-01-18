"""API routes for smell prediction from molecules."""

from fastapi import APIRouter, HTTPException

from ..schemas import (
    SmilesPredictionRequest,
    PredictionResponse,
    ValidationRequest,
    ValidationResponse,
    OdorCategoriesResponse,
)
from ...application.services.fragrance_service import FragranceService

router = APIRouter(prefix="/prediction", tags=["Prediction"])

# Initialize service
fragrance_service = FragranceService()


@router.post(
    "/predict",
    response_model=PredictionResponse,
    summary="Predict smell from molecule",
    description="Given a SMILES notation, predict the odor characteristics of the molecule."
)
async def predict_smell(request: SmilesPredictionRequest) -> PredictionResponse:
    """
    Predict the smell characteristics of a molecule from its SMILES notation.
    
    - **smiles**: SMILES notation string (e.g., "CCO" for ethanol)
    
    Returns odor predictions with confidence scores and a natural language description.
    """
    try:
        result = fragrance_service.predict_smell(request.smiles)
        
        if result is None:
            return PredictionResponse(
                success=False,
                smiles=request.smiles,
                error="Invalid SMILES notation. Please check your input."
            )
        
        return PredictionResponse(
            success=True,
            smiles=result.smiles,
            molecular_formula=result.molecular_formula,
            molecular_weight=result.molecular_weight,
            predictions=result.predictions,
            description=result.description,
            top_categories=result.top_categories,
            timestamp=result.timestamp,
        )
    except Exception as e:
        return PredictionResponse(
            success=False,
            smiles=request.smiles,
            error=f"Prediction failed: {str(e)}"
        )


@router.post(
    "/validate",
    response_model=ValidationResponse,
    summary="Validate SMILES notation",
    description="Check if a SMILES string is valid and get basic molecule info."
)
async def validate_smiles(request: ValidationRequest) -> ValidationResponse:
    """
    Validate a SMILES notation string.
    
    - **smiles**: SMILES notation string to validate
    
    Returns whether the SMILES is valid and basic molecular information.
    """
    result = fragrance_service.validate_molecule(request.smiles)
    
    if result["valid"]:
        return ValidationResponse(
            valid=True,
            formula=result.get("formula"),
            molecular_weight=result.get("molecular_weight"),
            num_atoms=result.get("num_atoms"),
        )
    else:
        return ValidationResponse(
            valid=False,
            error=result.get("error", "Invalid SMILES notation")
        )


@router.get(
    "/categories",
    response_model=OdorCategoriesResponse,
    summary="Get available odor categories",
    description="Get list of all available odor categories for prediction."
)
async def get_odor_categories() -> OdorCategoriesResponse:
    """Get all available odor categories."""
    categories = fragrance_service.get_available_odor_categories()
    return OdorCategoriesResponse(categories=categories)



