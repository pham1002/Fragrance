"""
Odor prediction model using molecular features.

This implementation uses a pre-trained model approach based on known
structure-odor relationships. The model predicts odor categories from
molecular fingerprints and physicochemical properties.
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Optional
import numpy as np

from ...domain.entities.fragrance import OdorCategory, Fragrance, ODOR_DESCRIPTIONS
from ...domain.value_objects.prediction_result import PredictionResult
from .molecular_processor import MolecularProcessor


# Known fragrance molecules database for reverse lookup and model training
# This is a curated dataset of well-known fragrance molecules
FRAGRANCE_DATABASE = [
    {
        "smiles": "CC(C)CCCC(C)CCO",  # Citronellol
        "name": "Citronellol",
        "odors": ["floral", "citrus", "fresh"],
        "description": "Rose-like floral with citrus notes"
    },
    {
        "smiles": "CC(=O)OCC(C)CCC=C(C)C",  # Citronellyl acetate
        "name": "Citronellyl acetate", 
        "odors": ["floral", "fruity", "fresh"],
        "description": "Fresh floral-fruity"
    },
    {
        "smiles": "CC(C)=CCCC(C)=CCO",  # Geraniol
        "name": "Geraniol",
        "odors": ["floral", "sweet", "citrus"],
        "description": "Sweet rose-like floral"
    },
    {
        "smiles": "CC(C)=CCCC(C)=CC=O",  # Citral
        "name": "Citral",
        "odors": ["citrus", "fresh", "herbal"],
        "description": "Strong lemon-like citrus"
    },
    {
        "smiles": "CC12CCC(CC1)C(C)(C)O2",  # Eucalyptol
        "name": "Eucalyptol",
        "odors": ["camphoraceous", "minty", "fresh"],
        "description": "Cooling eucalyptus"
    },
    {
        "smiles": "CC(C)C1CCC(C)CC1O",  # Menthol
        "name": "Menthol",
        "odors": ["minty", "fresh", "camphoraceous"],
        "description": "Strong cooling mint"
    },
    {
        "smiles": "CC1=CCC(CC1)C(C)=C",  # Limonene
        "name": "Limonene",
        "odors": ["citrus", "fresh", "fruity"],
        "description": "Fresh orange-lemon citrus"
    },
    {
        "smiles": "C=CC(C)(O)CCC=C(C)C",  # Linalool
        "name": "Linalool",
        "odors": ["floral", "fresh", "sweet"],
        "description": "Fresh floral lavender-like"
    },
    {
        "smiles": "CC1=CCC2CC1C2(C)C",  # Alpha-Pinene
        "name": "Alpha-Pinene",
        "odors": ["woody", "fresh", "herbal"],
        "description": "Fresh pine-like woody"
    },
    {
        "smiles": "CC(C)=CCC/C(C)=C/CO",  # Nerol
        "name": "Nerol",
        "odors": ["floral", "sweet", "citrus"],
        "description": "Sweet rose-neroli"
    },
    {
        "smiles": "CC(=O)Oc1ccccc1C(=O)O",  # Aspirin (for reference)
        "name": "Aspirin",
        "odors": ["herbal", "fresh"],
        "description": "Medicinal herbal"
    },
    {
        "smiles": "O=Cc1ccc(O)c(OC)c1",  # Vanillin
        "name": "Vanillin",
        "odors": ["vanilla", "sweet", "balsamic"],
        "description": "Sweet vanilla"
    },
    {
        "smiles": "COc1cc(C=O)ccc1O",  # Isovanillin
        "name": "Isovanillin",
        "odors": ["vanilla", "sweet", "powdery"],
        "description": "Soft vanilla-like"
    },
    {
        "smiles": "CC(C)Cc1ccc(C=O)cc1",  # Cuminaldehyde
        "name": "Cuminaldehyde",
        "odors": ["spicy", "herbal", "woody"],
        "description": "Cumin-like spicy"
    },
    {
        "smiles": "O=Cc1ccccc1",  # Benzaldehyde
        "name": "Benzaldehyde",
        "odors": ["sweet", "fruity"],
        "description": "Almond-cherry like"
    },
    {
        "smiles": "CC(=O)c1ccccc1",  # Acetophenone
        "name": "Acetophenone",
        "odors": ["sweet", "floral", "powdery"],
        "description": "Sweet almond-floral"
    },
    {
        "smiles": "CC/C=C\\CCCC(=O)OCC",  # Ethyl octanoate
        "name": "Ethyl octanoate",
        "odors": ["fruity", "sweet"],
        "description": "Fruity wine-like"
    },
    {
        "smiles": "CCCCCCCC=O",  # Octanal
        "name": "Octanal",
        "odors": ["citrus", "fresh", "green"],
        "description": "Fresh citrus-aldehydic"
    },
    {
        "smiles": "Cc1ccc(C(C)C)cc1O",  # Thymol
        "name": "Thymol",
        "odors": ["herbal", "spicy", "fresh"],
        "description": "Thyme-like herbal"
    },
    {
        "smiles": "Cc1ccc(O)c(C(C)C)c1",  # Carvacrol
        "name": "Carvacrol",
        "odors": ["herbal", "spicy", "woody"],
        "description": "Oregano-like herbal"
    },
    {
        "smiles": "CC12CCC(C(C)(C)O)CC1C1CCC3C(C)(C)CCCC3(C)C1CC2",  # Ambroxide
        "name": "Ambroxide",
        "odors": ["amber", "woody", "musky"],
        "description": "Warm amber-woody"
    },
    {
        "smiles": "CC1CCC(C(C)C)C(O)C1",  # Isopulegol  
        "name": "Isopulegol",
        "odors": ["minty", "fresh", "herbal"],
        "description": "Fresh minty-herbal"
    },
    {
        "smiles": "C=CC(C)(C)c1ccc(C)cc1",  # Para-cymene derivative
        "name": "p-Cymenene",
        "odors": ["citrus", "woody", "fresh"],
        "description": "Citrus-woody"
    },
    {
        "smiles": "CC(C)c1ccc(CCO)cc1",  # p-Cymen-7-ol
        "name": "Cuminyl alcohol",
        "odors": ["spicy", "herbal", "woody"],
        "description": "Cumin-like spicy herbal"
    },
    {
        "smiles": "O=C/C=C/c1ccccc1",  # Cinnamaldehyde
        "name": "Cinnamaldehyde",
        "odors": ["spicy", "sweet", "balsamic"],
        "description": "Warm cinnamon spicy"
    },
    {
        "smiles": "COC(=O)/C=C/c1ccccc1",  # Methyl cinnamate
        "name": "Methyl cinnamate",
        "odors": ["sweet", "fruity", "balsamic"],
        "description": "Sweet fruity-balsamic"
    },
    {
        "smiles": "CC(=O)OCCc1ccccc1",  # Phenethyl acetate
        "name": "Phenethyl acetate",
        "odors": ["floral", "sweet", "fruity"],
        "description": "Rose-like floral"
    },
    {
        "smiles": "OCCc1ccccc1",  # Phenethyl alcohol
        "name": "Phenethyl alcohol",
        "odors": ["floral", "sweet"],
        "description": "Rose-honey floral"
    },
    {
        "smiles": "CC(C)CCCC(C)(C)O",  # Tetrahydrolinalool
        "name": "Tetrahydrolinalool",
        "odors": ["floral", "fresh", "woody"],
        "description": "Fresh floral-woody"
    },
    {
        "smiles": "CCCCCCCCCC=O",  # Decanal
        "name": "Decanal",
        "odors": ["citrus", "fresh", "floral"],
        "description": "Fresh citrus-aldehydic"
    },
]


class OdorPredictor:
    """
    Predicts odor characteristics from molecular structure.
    
    Uses a combination of:
    1. Molecular fingerprint similarity to known fragrance molecules
    2. Structure-based rules for functional group odor associations
    """
    
    def __init__(self):
        self.processor = MolecularProcessor()
        self.database = FRAGRANCE_DATABASE
        self._precompute_fingerprints()
        
        # Functional group to odor associations
        self.functional_group_odors = {
            "aldehyde": ["fresh", "citrus", "green"],
            "alcohol": ["floral", "fresh", "sweet"],
            "ester": ["fruity", "sweet", "floral"],
            "ketone": ["sweet", "minty", "camphoraceous"],
            "phenol": ["herbal", "spicy", "woody"],
            "ether": ["fresh", "sweet", "herbal"],
            "terpene": ["fresh", "citrus", "woody"],
            "aromatic": ["sweet", "floral", "balsamic"],
            "sulfur": ["earthy", "musky"],
            "nitrogen": ["earthy", "musky", "green"],
        }
    
    def _precompute_fingerprints(self):
        """Pre-compute fingerprints for database molecules."""
        self.db_fingerprints = []
        for mol_data in self.database:
            fp = self.processor.smiles_to_fingerprint(mol_data["smiles"])
            if fp is not None:
                self.db_fingerprints.append({
                    "fingerprint": fp,
                    "data": mol_data
                })
    
    def _compute_similarity(self, fp1: np.ndarray, fp2: np.ndarray) -> float:
        """Compute Tanimoto similarity between fingerprints."""
        intersection = np.sum(np.logical_and(fp1, fp2))
        union = np.sum(np.logical_or(fp1, fp2))
        if union == 0:
            return 0.0
        return float(intersection / union)
    
    def _detect_functional_groups(self, smiles: str) -> List[str]:
        """Detect functional groups in a molecule from SMILES."""
        groups = []
        
        # Simple pattern matching for functional groups
        if "=O" in smiles and "C=O" in smiles:
            if "OC=O" in smiles or "C(=O)O" in smiles:
                groups.append("ester")
            elif "C=O" in smiles and not "C(=O)O" in smiles:
                groups.append("aldehyde")
        
        if "O" in smiles and "=O" not in smiles:
            if "c" in smiles.lower() and "O" in smiles:
                groups.append("phenol")
            else:
                groups.append("alcohol")
        
        if "CC(C)" in smiles or "C=C" in smiles:
            groups.append("terpene")
        
        if "c1ccc" in smiles or "c1cc" in smiles:
            groups.append("aromatic")
        
        if "S" in smiles:
            groups.append("sulfur")
        
        if "N" in smiles:
            groups.append("nitrogen")
        
        return groups
    
    def predict(self, smiles: str) -> Optional[Dict[str, float]]:
        """
        Predict odor categories for a molecule.
        
        Args:
            smiles: SMILES notation string
            
        Returns:
            Dictionary mapping odor categories to confidence scores (0-1)
        """
        # Get fingerprint for input molecule
        input_fp = self.processor.smiles_to_fingerprint(smiles)
        if input_fp is None:
            return None
        
        # Initialize scores for all categories
        odor_scores = {cat.value: 0.0 for cat in OdorCategory}
        
        # Find similar molecules in database
        similarities = []
        for db_entry in self.db_fingerprints:
            sim = self._compute_similarity(input_fp, db_entry["fingerprint"])
            if sim > 0.1:  # Only consider somewhat similar molecules
                similarities.append((sim, db_entry["data"]))
        
        # Weight odor predictions by similarity
        total_weight = 0.0
        for sim, mol_data in similarities:
            weight = sim ** 2  # Square similarity for stronger weighting
            total_weight += weight
            for odor in mol_data["odors"]:
                if odor in odor_scores:
                    odor_scores[odor] += weight
        
        # Normalize similarity-based scores
        if total_weight > 0:
            for odor in odor_scores:
                odor_scores[odor] /= total_weight
        
        # Add functional group contributions
        functional_groups = self._detect_functional_groups(smiles)
        for group in functional_groups:
            if group in self.functional_group_odors:
                for odor in self.functional_group_odors[group]:
                    if odor in odor_scores:
                        odor_scores[odor] = min(1.0, odor_scores[odor] + 0.15)
        
        # Normalize all scores to 0-1 range
        max_score = max(odor_scores.values()) if odor_scores else 1.0
        if max_score > 0:
            for odor in odor_scores:
                odor_scores[odor] = round(odor_scores[odor] / max_score, 3)
        
        return odor_scores
    
    def search_by_odor(
        self, 
        odor_categories: List[str], 
        limit: int = 10
    ) -> List[dict]:
        """
        Search database for molecules matching odor categories.
        
        Args:
            odor_categories: List of odor category names
            limit: Maximum results to return
            
        Returns:
            List of matching molecule dictionaries
        """
        results = []
        odor_set = set(c.lower() for c in odor_categories)
        
        for mol_data in self.database:
            mol_odors = set(o.lower() for o in mol_data["odors"])
            overlap = len(odor_set & mol_odors)
            if overlap > 0:
                results.append({
                    **mol_data,
                    "match_score": overlap / len(odor_set)
                })
        
        # Sort by match score
        results.sort(key=lambda x: x["match_score"], reverse=True)
        return results[:limit]
    
    def get_prediction_result(self, smiles: str) -> Optional[PredictionResult]:
        """
        Get complete prediction result for a molecule.
        
        Args:
            smiles: SMILES notation string
            
        Returns:
            PredictionResult object or None if invalid SMILES
        """
        # Validate and get molecule info
        mol_info = self.processor.get_molecule_info(smiles)
        if mol_info is None:
            return None
        
        # Get odor predictions
        predictions = self.predict(smiles)
        if predictions is None:
            return None
        
        # Create fragrance object for description generation
        fragrance = Fragrance(
            predictions={OdorCategory(k): v for k, v in predictions.items() if v > 0}
        )
        description = fragrance.generate_description()
        
        # Get top categories
        sorted_preds = sorted(predictions.items(), key=lambda x: x[1], reverse=True)
        top_categories = [cat for cat, score in sorted_preds[:5] if score > 0.2]
        
        return PredictionResult(
            smiles=smiles,
            predictions=predictions,
            description=description,
            top_categories=top_categories,
            molecular_formula=mol_info["formula"],
            molecular_weight=mol_info["molecular_weight"],
        )



