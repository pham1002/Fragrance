# Fragrance AI

A molecular scent prediction application that predicts fragrance characteristics from chemical structures and finds molecules matching desired scents.

## Tech Stack

- **Backend**: FastAPI with DDD (Domain-Driven Design) architecture
- **Frontend**: Next.js 15 with TypeScript and Tailwind CSS
- **ML**: RDKit for molecular processing, fingerprint-based odor prediction

## Features

### Molecule → Scent

Enter a molecule's SMILES notation to predict its fragrance profile with:

- Confidence scores across 20+ odor categories
- Natural language scent description
- Molecular formula and weight

### Scent → Molecule

Select desired odor characteristics to find matching molecules from the fragrance database.

## Project Structure

```
fragrance/
├── backend/
│   ├── app/
│   │   ├── domain/           # DDD Domain Layer
│   │   │   ├── entities/     # Molecule, Fragrance
│   │   │   ├── value_objects/# PredictionResult, MolecularFeatures
│   │   │   └── services/     # FragrancePredictorInterface
│   │   ├── application/      # Application Services
│   │   │   └── services/     # FragranceService
│   │   ├── infrastructure/   # External Integrations
│   │   │   └── ml/           # OdorPredictor, MolecularProcessor
│   │   └── api/              # FastAPI Routes
│   │       ├── schemas.py
│   │       └── routes/
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── app/              # Next.js App Router
│   │   ├── components/       # React Components
│   │   └── lib/              # API Client
│   └── package.json
└── ReadMe.md
```

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- npm

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

The frontend will be available at `http://localhost:3000`

## API Endpoints

### Prediction

- `POST /api/prediction/predict` - Predict smell from SMILES
- `POST /api/prediction/validate` - Validate SMILES notation
- `GET /api/prediction/categories` - Get available odor categories

### Search

- `POST /api/search/by-odor` - Search molecules by odor categories

## SMILES Examples

| SMILES                | Molecule       | Scent            |
| --------------------- | -------------- | ---------------- |
| `CC(C)=CCCC(C)=CCO`   | Geraniol       | Rose-like floral |
| `CC1=CCC(CC1)C(C)=C`  | Limonene       | Citrus orange    |
| `O=Cc1ccc(O)c(OC)c1`  | Vanillin       | Sweet vanilla    |
| `C=CC(C)(O)CCC=C(C)C` | Linalool       | Lavender floral  |
| `O=C/C=C/c1ccccc1`    | Cinnamaldehyde | Warm cinnamon    |

## Odor Categories

The system predicts across 20 fragrance categories:

- **Floral**: Rose, jasmine, lily
- **Woody**: Cedar, sandalwood, oak
- **Citrus**: Lemon, orange, bergamot
- **Fruity**: Apple, peach, berry
- **Spicy**: Cinnamon, clove, pepper
- **Sweet**: Sugary, confectionery
- **Herbal**: Lavender, rosemary, thyme
- **Musky**: Animalic musk
- **Fresh**: Clean, airy
- **Green**: Leafy, grassy
- **Earthy**: Soil-like
- **Balsamic**: Resinous
- **Marine**: Oceanic
- **Powdery**: Soft, delicate
- **Amber**: Warm resin
- **Vanilla**: Creamy vanilla
- **Leather**: Rich leather
- **Smoky**: Charred, incense
- **Minty**: Cool mint
- **Camphoraceous**: Sharp, medicinal

## License

MIT
