"""
Comparison Page Assembly Agent
Assembles Comparison pages between two products.
"""
from typing import Dict, Any, List
from content_system.models import InternalProductModel
from templates.page_templates import ComparisonPageTemplate
from content_blocks.logic_blocks import ContentLogicBlocks


class ComparisonPageAgent:
    """Agent that assembles Comparison pages."""
    
    def __init__(self):
        self.template = ComparisonPageTemplate()
    
    def assemble_page(self, product_a: InternalProductModel, product_b: InternalProductModel) -> Dict[str, Any]:
        """Assemble Comparison page between two products."""
        # Build comparison table
        comparison_table = self._build_comparison_table(product_a, product_b)
        
        # Build ingredient comparison
        ingredient_comparison = {
            "product_a": product_a.ingredients,
            "product_b": product_b.ingredients,
            "shared": list(set(product_a.ingredients) & set(product_b.ingredients)),
            "unique_to_a": list(set(product_a.ingredients) - set(product_b.ingredients)),
            "unique_to_b": list(set(product_b.ingredients) - set(product_a.ingredients))
        }
        
        # Build benefit comparison
        benefit_comparison = {
            "product_a": product_a.benefits,
            "product_b": product_b.benefits,
            "shared": list(set(product_a.benefits) & set(product_b.benefits)),
            "unique_to_a": list(set(product_a.benefits) - set(product_b.benefits)),
            "unique_to_b": list(set(product_b.benefits) - set(product_a.benefits))
        }
        
        # Price comparison
        price_a = ContentLogicBlocks.format_price(product_a.price_currency, product_a.price_value)
        price_b = ContentLogicBlocks.format_price(product_b.price_currency, product_b.price_value)
        price_comparison = f"{product_a.name}: {price_a['formatted']} | {product_b.name}: {price_b['formatted']}"
        
        # Generate recommendation hint
        recommendation_hint = self._generate_recommendation(product_a, product_b, comparison_table)
        
        # Winner by category
        winner_by_category = self._determine_winners_by_category(comparison_table)
        
        # Prepare data for template
        template_data = {
            "left_product": {
                "name": product_a.name,
                "concentration": product_a.concentration,
                "price": price_a,
                "skin_types": product_a.skin_types,
                "ingredients": product_a.ingredients,
                "benefits": product_a.benefits
            },
            "right_product": {
                "name": product_b.name,
                "concentration": product_b.concentration,
                "price": price_b,
                "skin_types": product_b.skin_types,
                "ingredients": product_b.ingredients,
                "benefits": product_b.benefits
            },
            "comparison_table": comparison_table,
            "ingredient_comparison": ingredient_comparison,
            "benefit_comparison": benefit_comparison,
            "price_comparison": price_comparison,
            "recommendation_hint": recommendation_hint,
            "winner_by_category": winner_by_category
        }
        
        # Render using template
        return self.template.render(template_data)
    
    def _build_comparison_table(self, product_a: InternalProductModel, product_b: InternalProductModel) -> List[Dict[str, str]]:
        """Build comparison table with key features."""
        features = [
            ("Product Name", product_a.name, product_b.name),
            ("Concentration", product_a.concentration, product_b.concentration),
            ("Price", f"{product_a.price_currency}{product_a.price_value:.2f}", 
             f"{product_b.price_currency}{product_b.price_value:.2f}"),
            ("Skin Types", ", ".join(product_a.skin_types), ", ".join(product_b.skin_types)),
            ("Key Ingredients", ", ".join(product_a.ingredients), ", ".join(product_b.ingredients)),
            ("Benefits", ", ".join(product_a.benefits), ", ".join(product_b.benefits)),
            ("Number of Ingredients", str(len(product_a.ingredients)), str(len(product_b.ingredients))),
            ("Number of Benefits", str(len(product_a.benefits)), str(len(product_b.benefits)))
        ]
        
        comparison_table = []
        for feature, value_a, value_b in features:
            comparison_table.append(ContentLogicBlocks.format_comparison_feature(feature, value_a, value_b))
        
        return comparison_table
    
    def _generate_recommendation(self, product_a: InternalProductModel, product_b: InternalProductModel, 
                                comparison_table: List[Dict[str, str]]) -> str:
        """Generate recommendation hint based on comparison."""
        # Count winners
        a_wins = sum(1 for item in comparison_table if item.get('winner') == 'product_a')
        b_wins = sum(1 for item in comparison_table if item.get('winner') == 'product_b')
        
        if a_wins > b_wins:
            return f"{product_a.name} may be better for users seeking {', '.join(product_a.benefits[:2])}."
        elif b_wins > a_wins:
            return f"{product_b.name} may be better for users seeking {', '.join(product_b.benefits[:2])}."
        else:
            return "Both products have their strengths. Choose based on your specific skin type and needs."
    
    def _determine_winners_by_category(self, comparison_table: List[Dict[str, str]]) -> Dict[str, str]:
        """Determine winners by category."""
        winners = {}
        for item in comparison_table:
            feature = item.get('feature', '')
            winner = item.get('winner', 'tie')
            
            if 'price' in feature.lower():
                winners['price'] = winner
            elif 'ingredient' in feature.lower():
                winners['ingredients'] = winner
            elif 'benefit' in feature.lower():
                winners['benefits'] = winner
            elif 'skin' in feature.lower():
                winners['skin_types'] = winner
        
        return winners

