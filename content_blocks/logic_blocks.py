"""
Content Logic Blocks
Reusable functions that apply rules to transform data into copy.
"""
from typing import List, Dict, Any
from content_system.models import InternalProductModel


class ContentLogicBlocks:
    """Reusable content transformation logic."""
    
    @staticmethod
    def format_price(currency: str, value: float) -> Dict[str, Any]:
        """Format price into structured object."""
        return {
            "currency": currency,
            "value": value,
            "formatted": f"{currency}{value:.2f}" if value else "N/A"
        }
    
    @staticmethod
    def generate_short_summary(product: InternalProductModel) -> str:
        """Generate a short product summary."""
        benefits_str = ", ".join(product.benefits[:2])
        return f"{product.name} is a {product.concentration} serum designed for {', '.join(product.skin_types)} skin types. Key benefits include {benefits_str}."
    
    @staticmethod
    def format_ingredients_list(ingredients: List[str]) -> List[Dict[str, str]]:
        """Format ingredients into structured list with descriptions."""
        formatted = []
        for ing in ingredients:
            formatted.append({
                "name": ing,
                "description": ContentLogicBlocks._get_ingredient_description(ing)
            })
        return formatted
    
    @staticmethod
    def _get_ingredient_description(ingredient: str) -> str:
        """Get description for common ingredients."""
        descriptions = {
            "Vitamin C": "Antioxidant that brightens skin and reduces dark spots",
            "Hyaluronic Acid": "Hydrating ingredient that plumps and moisturizes skin",
            "Niacinamide": "Vitamin B3 that reduces inflammation and improves skin texture",
            "Retinol": "Vitamin A derivative that promotes cell turnover",
            "Peptides": "Amino acid chains that support collagen production"
        }
        return descriptions.get(ingredient, "Active ingredient with skincare benefits")
    
    @staticmethod
    def generate_usage_section(instructions: str) -> Dict[str, Any]:
        """Generate structured usage section."""
        return {
            "title": "How to Use",
            "instructions": instructions,
            "steps": ContentLogicBlocks._parse_usage_steps(instructions),
            "frequency": ContentLogicBlocks._extract_frequency(instructions),
            "best_time": ContentLogicBlocks._extract_best_time(instructions)
        }
    
    @staticmethod
    def _parse_usage_steps(instructions: str) -> List[str]:
        """Parse usage instructions into steps."""
        # Simple parsing - split by common separators
        steps = []
        for sep in ['\n', '. ', '; ', ', ']:
            if sep in instructions:
                steps = [s.strip() for s in instructions.split(sep) if s.strip()]
                break
        
        if not steps:
            steps = [instructions]
        
        return steps[:5]  # Limit to 5 steps
    
    @staticmethod
    def _extract_frequency(instructions: str) -> str:
        """Extract usage frequency from instructions."""
        instructions_lower = instructions.lower()
        if "daily" in instructions_lower:
            return "Daily"
        elif "twice" in instructions_lower or "2x" in instructions_lower:
            return "Twice daily"
        elif "weekly" in instructions_lower:
            return "Weekly"
        elif "morning" in instructions_lower and "night" in instructions_lower:
            return "Morning and night"
        elif "morning" in instructions_lower:
            return "Morning"
        elif "night" in instructions_lower or "evening" in instructions_lower:
            return "Night"
        return "As directed"
    
    @staticmethod
    def _extract_best_time(instructions: str) -> str:
        """Extract best time of day from instructions."""
        instructions_lower = instructions.lower()
        if "morning" in instructions_lower:
            return "Morning"
        elif "night" in instructions_lower or "evening" in instructions_lower:
            return "Night"
        elif "before sunscreen" in instructions_lower or "before spf" in instructions_lower:
            return "Morning (before sunscreen)"
        return "As needed"
    
    @staticmethod
    def generate_safety_section(side_effects: str) -> Dict[str, Any]:
        """Generate structured safety/side effects section."""
        return {
            "title": "Safety & Side Effects",
            "side_effects": side_effects,
            "warnings": ContentLogicBlocks._extract_warnings(side_effects),
            "precautions": ContentLogicBlocks._generate_precautions(side_effects)
        }
    
    @staticmethod
    def _extract_warnings(side_effects: str) -> List[str]:
        """Extract warnings from side effects text."""
        warnings = []
        side_effects_lower = side_effects.lower()
        
        if "sensitive" in side_effects_lower:
            warnings.append("May cause irritation for sensitive skin")
        if "tingling" in side_effects_lower:
            warnings.append("Mild tingling sensation may occur")
        if "redness" in side_effects_lower:
            warnings.append("Temporary redness may appear")
        if "dry" in side_effects_lower:
            warnings.append("May cause dryness")
        
        return warnings if warnings else ["Generally well-tolerated"]
    
    @staticmethod
    def _generate_precautions(side_effects: str) -> List[str]:
        """Generate precautionary advice."""
        precautions = [
            "Perform a patch test before first use",
            "Avoid contact with eyes",
            "Discontinue use if severe irritation occurs"
        ]
        
        side_effects_lower = side_effects.lower()
        if "sensitive" in side_effects_lower:
            precautions.insert(0, "Use with caution if you have sensitive skin")
        
        return precautions
    
    @staticmethod
    def generate_key_features(product: InternalProductModel) -> List[str]:
        """Generate key feature highlights."""
        features = []
        
        if product.concentration:
            features.append(f"{product.concentration} active formula")
        
        if product.ingredients:
            features.append(f"Contains {len(product.ingredients)} key ingredients")
        
        if product.benefits:
            features.append(f"{len(product.benefits)} proven benefits")
        
        if product.skin_types:
            features.append(f"Suitable for {', '.join(product.skin_types)} skin")
        
        return features
    
    @staticmethod
    def format_comparison_feature(feature: str, product_a_value: str, product_b_value: str) -> Dict[str, str]:
        """Format a single comparison feature."""
        return {
            "feature": feature,
            "product_a": product_a_value,
            "product_b": product_b_value,
            "winner": ContentLogicBlocks._determine_winner(feature, product_a_value, product_b_value)
        }
    
    @staticmethod
    def _determine_winner(feature: str, value_a: str, value_b: str) -> str:
        """Determine which product wins for a given feature."""
        feature_lower = feature.lower()
        
        if "price" in feature_lower:
            try:
                price_a = float(''.join(filter(str.isdigit, value_a)) or '0')
                price_b = float(''.join(filter(str.isdigit, value_b)) or '0')
                if price_a < price_b:
                    return "product_a"
                elif price_b < price_a:
                    return "product_b"
            except (ValueError, TypeError):
                pass
        
        if "ingredient" in feature_lower:
            count_a = len(value_a.split(',')) if isinstance(value_a, str) else 0
            count_b = len(value_b.split(',')) if isinstance(value_b, str) else 0
            if count_a > count_b:
                return "product_a"
            elif count_b > count_a:
                return "product_b"
        
        return "tie"

