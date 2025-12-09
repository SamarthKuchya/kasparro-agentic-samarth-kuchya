"""
Product Page Assembly Agent
Assembles Product Description pages from product data.
"""
from typing import Dict, Any
from content_system.models import InternalProductModel, ProductPage
from templates.page_templates import ProductPageTemplate
from content_blocks.logic_blocks import ContentLogicBlocks


class ProductPageAgent:
    """Agent that assembles Product Description pages."""
    
    def __init__(self):
        self.template = ProductPageTemplate()
    
    def assemble_page(self, product: InternalProductModel) -> Dict[str, Any]:
        """Assemble Product Description page from product data."""
        # Use content logic blocks to transform data
        short_summary = ContentLogicBlocks.generate_short_summary(product)
        price = ContentLogicBlocks.format_price(product.price_currency, product.price_value)
        key_features = ContentLogicBlocks.generate_key_features(product)
        usage_section = ContentLogicBlocks.generate_usage_section(product.usage_instructions)
        safety_section = ContentLogicBlocks.generate_safety_section(product.side_effects)
        ingredients_formatted = ContentLogicBlocks.format_ingredients_list(product.ingredients)
        
        # Create sections
        sections = {
            "overview": {
                "title": "Overview",
                "content": short_summary
            },
            "ingredients": {
                "title": "Key Ingredients",
                "content": ingredients_formatted,
                "description": f"{product.name} contains {len(product.ingredients)} key active ingredients."
            },
            "benefits": {
                "title": "Benefits",
                "content": product.benefits,
                "description": f"Regular use of {product.name} provides multiple skincare benefits."
            },
            "usage": usage_section,
            "safety": safety_section,
            "suitable_for": {
                "title": "Suitable For",
                "content": product.skin_types,
                "description": f"Designed specifically for {', '.join(product.skin_types)} skin types."
            }
        }
        
        # Prepare data for template
        template_data = {
            "product_name": product.name,
            "short_summary": short_summary,
            "price": price,
            "concentration": product.concentration,
            "skin_type": product.skin_types,
            "ingredients": [ing['name'] for ing in ingredients_formatted],
            "sections": sections,
            "key_features": key_features,
            "usage_instructions": product.usage_instructions,
            "side_effects": product.side_effects
        }
        
        # Render using template
        return self.template.render(template_data)

