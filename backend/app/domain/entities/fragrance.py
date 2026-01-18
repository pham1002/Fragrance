"""Fragrance entity and odor categories."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional


class OdorCategory(str, Enum):
    """Standard odor categories for fragrance classification."""
    FLORAL = "floral"
    WOODY = "woody"
    CITRUS = "citrus"
    FRUITY = "fruity"
    SPICY = "spicy"
    SWEET = "sweet"
    HERBAL = "herbal"
    MUSKY = "musky"
    FRESH = "fresh"
    GREEN = "green"
    EARTHY = "earthy"
    BALSAMIC = "balsamic"
    MARINE = "marine"
    POWDERY = "powdery"
    AMBER = "amber"
    VANILLA = "vanilla"
    LEATHER = "leather"
    SMOKY = "smoky"
    MINTY = "minty"
    CAMPHORACEOUS = "camphoraceous"


# Descriptive mappings for generating text descriptions
ODOR_DESCRIPTIONS = {
    OdorCategory.FLORAL: "delicate flower-like notes reminiscent of roses, jasmine, or lilies",
    OdorCategory.WOODY: "warm, earthy wood tones like cedar, sandalwood, or oak",
    OdorCategory.CITRUS: "bright, zesty citrus notes of lemon, orange, or bergamot",
    OdorCategory.FRUITY: "sweet, juicy fruit aromas like apple, peach, or berry",
    OdorCategory.SPICY: "warm spice notes of cinnamon, clove, or pepper",
    OdorCategory.SWEET: "sugary, confectionery sweetness",
    OdorCategory.HERBAL: "fresh herb notes like lavender, rosemary, or thyme",
    OdorCategory.MUSKY: "sensual, animalic musk undertones",
    OdorCategory.FRESH: "clean, crisp, airy freshness",
    OdorCategory.GREEN: "leafy, grassy green notes",
    OdorCategory.EARTHY: "rich, soil-like earthiness",
    OdorCategory.BALSAMIC: "warm, resinous balsam notes",
    OdorCategory.MARINE: "oceanic, aquatic sea breeze notes",
    OdorCategory.POWDERY: "soft, powder-like delicacy",
    OdorCategory.AMBER: "warm, rich amber resin notes",
    OdorCategory.VANILLA: "creamy, sweet vanilla bean",
    OdorCategory.LEATHER: "rich, smoky leather accords",
    OdorCategory.SMOKY: "charred, smoky, incense-like notes",
    OdorCategory.MINTY: "cool, refreshing mint sensation",
    OdorCategory.CAMPHORACEOUS: "sharp, medicinal camphor notes",
}


@dataclass
class Fragrance:
    """
    Domain entity representing a fragrance prediction result.
    
    Attributes:
        predictions: Dictionary mapping odor categories to confidence scores (0-1)
        description: Generated text description of the scent
        top_notes: Primary/strongest scent characteristics
    """
    predictions: Dict[OdorCategory, float] = field(default_factory=dict)
    description: Optional[str] = None
    top_notes: List[OdorCategory] = field(default_factory=list)
    
    def get_top_predictions(self, n: int = 5, threshold: float = 0.1) -> Dict[OdorCategory, float]:
        """Get top N predictions above threshold, sorted by confidence."""
        filtered = {k: v for k, v in self.predictions.items() if v >= threshold}
        sorted_preds = sorted(filtered.items(), key=lambda x: x[1], reverse=True)
        return dict(sorted_preds[:n])
    
    def generate_description(self) -> str:
        """Generate a natural language description of the fragrance."""
        top_preds = self.get_top_predictions(n=4, threshold=0.2)
        
        if not top_preds:
            return "A subtle, barely perceptible scent."
        
        categories = list(top_preds.keys())
        
        if len(categories) == 1:
            cat = categories[0]
            return f"A distinctly {cat.value} scent with {ODOR_DESCRIPTIONS[cat]}."
        
        primary = categories[0]
        secondary = categories[1:]
        
        secondary_names = [c.value for c in secondary]
        if len(secondary_names) > 1:
            secondary_str = ", ".join(secondary_names[:-1]) + f" and {secondary_names[-1]}"
        else:
            secondary_str = secondary_names[0]
        
        description = f"A predominantly {primary.value} fragrance with {ODOR_DESCRIPTIONS[primary]}. "
        description += f"Complemented by {secondary_str} undertones."
        
        self.description = description
        return description



