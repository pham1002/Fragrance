"""API routes for searching molecules by smell."""

from fastapi import APIRouter

from ..schemas import (
    OdorSearchRequest,
    OdorSearchResponse,
    MoleculeResult,
)
from ...application.services.fragrance_service import FragranceService

router = APIRouter(prefix="/search", tags=["Search"])

# Initialize service
fragrance_service = FragranceService()


@router.post(
    "/by-odor",
    response_model=OdorSearchResponse,
    summary="Search molecules by smell",
    description="Find molecules that match given odor categories."
)
async def search_by_odor(request: OdorSearchRequest) -> OdorSearchResponse:
    """
    Search for molecules matching given odor characteristics.
    
    - **odor_categories**: List of odor categories to match (e.g., ["floral", "sweet"])
    - **limit**: Maximum number of results (default: 10)
    
    Returns molecules from the database that match the specified odors.
    """
    try:
        # Validate odor categories
        available_categories = fragrance_service.get_available_odor_categories()
        invalid_categories = [
            cat for cat in request.odor_categories 
            if cat.lower() not in [c.lower() for c in available_categories]
        ]
        
        if invalid_categories:
            return OdorSearchResponse(
                success=False,
                query=request.odor_categories,
                results=[],
                total_results=0,
                error=f"Invalid odor categories: {', '.join(invalid_categories)}. "
                      f"Available categories: {', '.join(available_categories)}"
            )
        
        results = fragrance_service.search_molecules_by_smell(
            request.odor_categories,
            request.limit
        )
        
        molecule_results = [
            MoleculeResult(
                smiles=mol["smiles"],
                name=mol["name"],
                odors=mol["odors"],
                description=mol["description"],
                match_score=mol["match_score"]
            )
            for mol in results
        ]
        
        return OdorSearchResponse(
            success=True,
            query=request.odor_categories,
            results=molecule_results,
            total_results=len(molecule_results),
        )
    except Exception as e:
        return OdorSearchResponse(
            success=False,
            query=request.odor_categories,
            results=[],
            total_results=0,
            error=f"Search failed: {str(e)}"
        )



