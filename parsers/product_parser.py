"""
Product Data Parser Module
Converts raw product data into clean internal models.
"""
import json
import re
from typing import Dict, Any, List
from content_system.models import RawProductData, InternalProductModel


class ProductParser:
    """Parses raw product data into structured internal models."""
    
    @staticmethod
    def parse_from_json(file_path: str) -> InternalProductModel:
        """Parse product data from JSON file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
        return ProductParser.parse_from_dict(raw_data)
    
    @staticmethod
    def parse_from_dict(raw_data: Dict[str, Any]) -> InternalProductModel:
        """Parse product data from dictionary."""
        raw_product = RawProductData.from_dict(raw_data)
        return ProductParser._convert_to_internal_model(raw_product)
    
    @staticmethod
    def _convert_to_internal_model(raw: RawProductData) -> InternalProductModel:
        """Convert raw product data to internal model with cleaned structure."""
        # Parse skin types (comma-separated)
        skin_types = [s.strip() for s in raw.skin_type.split(',') if s.strip()]
        
        # Parse ingredients (comma-separated)
        ingredients = [i.strip() for i in raw.key_ingredients.split(',') if i.strip()]
        
        # Parse benefits (comma-separated)
        benefits = [b.strip() for b in raw.benefits.split(',') if b.strip()]
        
        # Parse price
        price_currency, price_value = ProductParser._parse_price(raw.price)
        
        return InternalProductModel(
            name=raw.product_name.strip(),
            concentration=raw.concentration.strip(),
            skin_types=skin_types,
            ingredients=ingredients,
            benefits=benefits,
            usage_instructions=raw.how_to_use.strip(),
            side_effects=raw.side_effects.strip(),
            price_currency=price_currency,
            price_value=price_value
        )
    
    @staticmethod
    def _parse_price(price_str: str) -> tuple[str, float]:
        """Extract currency and numeric value from price string."""
        price_str = price_str.strip()
        
        # Extract currency symbol
        currency = "₹" if "₹" in price_str else "$" if "$" in price_str else "USD"
        
        # Extract numeric value
        numbers = re.findall(r'\d+\.?\d*', price_str)
        if numbers:
            value = float(numbers[0])
        else:
            value = 0.0
        
        return currency, value

