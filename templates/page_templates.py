"""
Page Templates
Defines structure and format for different page types.
"""
from typing import Dict, Any, List
from dataclasses import dataclass


@dataclass
class Template:
    """Base template class."""
    name: str
    structure: Dict[str, Any]
    
    def render(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Render template with provided data."""
        raise NotImplementedError


class FAQPageTemplate(Template):
    """Template for FAQ pages."""
    
    def __init__(self):
        super().__init__(
            name="FAQ Page",
            structure={
                "page_type": "faq",
                "title": "",
                "product_name": "",
                "meta_description": "",
                "faqs": []
            }
        )
    
    def render(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Render FAQ page from data."""
        return {
            "page_type": "faq",
            "title": data.get("title", f"FAQ - {data.get('product_name', 'Product')}"),
            "product_name": data.get("product_name", ""),
            "meta_description": data.get("meta_description", ""),
            "faqs": data.get("faqs", []),
            "total_questions": len(data.get("faqs", [])),
            "categories": list(set(faq.get("category", "") for faq in data.get("faqs", [])))
        }


class ProductPageTemplate(Template):
    """Template for Product Description pages."""
    
    def __init__(self):
        super().__init__(
            name="Product Description Page",
            structure={
                "page_type": "product",
                "product_name": "",
                "short_summary": "",
                "price": {},
                "concentration": "",
                "skin_type": [],
                "ingredients": [],
                "sections": {}
            }
        )
    
    def render(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Render Product page from data."""
        return {
            "page_type": "product",
            "product_name": data.get("product_name", ""),
            "short_summary": data.get("short_summary", ""),
            "price": data.get("price", {}),
            "concentration": data.get("concentration", ""),
            "skin_type": data.get("skin_type", []),
            "ingredients": data.get("ingredients", []),
            "sections": data.get("sections", {}),
            "key_features": data.get("key_features", []),
            "usage_instructions": data.get("usage_instructions", ""),
            "side_effects": data.get("side_effects", "")
        }


class ComparisonPageTemplate(Template):
    """Template for Comparison pages."""
    
    def __init__(self):
        super().__init__(
            name="Comparison Page",
            structure={
                "page_type": "comparison",
                "left_product": {},
                "right_product": {},
                "comparison_table": [],
                "ingredient_comparison": {},
                "benefit_comparison": {},
                "price_comparison": "",
                "recommendation_hint": ""
            }
        )
    
    def render(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Render Comparison page from data."""
        return {
            "page_type": "comparison",
            "left_product": data.get("left_product", {}),
            "right_product": data.get("right_product", {}),
            "comparison_table": data.get("comparison_table", []),
            "ingredient_comparison": data.get("ingredient_comparison", {}),
            "benefit_comparison": data.get("benefit_comparison", {}),
            "price_comparison": data.get("price_comparison", ""),
            "recommendation_hint": data.get("recommendation_hint", ""),
            "winner_by_category": data.get("winner_by_category", {})
        }

