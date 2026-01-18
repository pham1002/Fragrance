"""
Fragrance Prediction API

FastAPI application for predicting odor characteristics from molecular structures.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import prediction_router, search_router

# Create FastAPI application
app = FastAPI(
    title="Fragrance Prediction API",
    description="""
    An API for predicting fragrance characteristics from molecular structures.
    
    ## Features
    
    - **Smell Prediction**: Given a molecule's SMILES notation, predict its odor characteristics
    - **Molecule Search**: Find molecules that match given smell descriptions
    - **SMILES Validation**: Validate molecular formulas before prediction
    
    ## SMILES Notation
    
    SMILES (Simplified Molecular Input Line Entry System) is a notation for 
    describing molecular structures. Examples:
    
    - `CCO` - Ethanol
    - `CC(C)=CCCC(C)=CCO` - Geraniol (rose-like floral)
    - `CC1=CCC(CC1)C(C)=C` - Limonene (citrus)
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Configure CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(prediction_router, prefix="/api")
app.include_router(search_router, prefix="/api")


@app.get("/", tags=["Health"])
async def root():
    """Root endpoint - API health check."""
    return {
        "message": "Fragrance Prediction API",
        "status": "healthy",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)



