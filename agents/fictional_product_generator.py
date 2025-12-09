"""
Fictional Product Generator
Creates a structured fictional product for comparison.
"""
from typing import Dict, Any
from content_system.models import InternalProductModel


class FictionalProductGenerator:
    """Generates a fictional but structured product for comparison."""
    
    @staticmethod
    def generate_product_b() -> InternalProductModel:
        """Generate a fictional Product B for comparison with GlowBoost."""
        return InternalProductModel(
            name="RadiantGlow Niacinamide Serum",
            concentration="5% Niacinamide + 2% Hyaluronic Acid",
            skin_types=["Dry", "Sensitive", "Combination"],
            ingredients=["Niacinamide", "Hyaluronic Acid", "Ceramides", "Peptides"],
            benefits=["Reduces redness", "Improves texture", "Minimizes pores", "Hydrates deeply"],
            usage_instructions="Apply 3-4 drops in the evening after cleansing. Can be used daily or every other day for sensitive skin.",
            side_effects="Rare: mild dryness in very dry climates. Generally well-tolerated.",
            price_currency="₹",
            price_value=899.0
        )
    
    @staticmethod
    def to_dict() -> Dict[str, Any]:
        """Return Product B as dictionary."""
        product = FictionalProductGenerator.generate_product_b()
        return product.to_dict()

