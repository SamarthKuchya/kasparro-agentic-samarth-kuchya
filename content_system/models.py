from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import List, Dict, Any


@dataclass
class RawProductData:
    """Raw input schema matching the provided dataset."""

    product_name: str
    concentration: str
    skin_type: str
    key_ingredients: str
    benefits: str
    how_to_use: str
    side_effects: str
    price: str

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "RawProductData":
        return RawProductData(
            product_name=data.get("Product Name", "").strip(),
            concentration=data.get("Concentration", "").strip(),
            skin_type=data.get("Skin Type", "").strip(),
            key_ingredients=data.get("Key Ingredients", "").strip(),
            benefits=data.get("Benefits", "").strip(),
            how_to_use=data.get("How to Use", "").strip(),
            side_effects=data.get("Side Effects", "").strip(),
            price=data.get("Price", "").strip(),
        )


@dataclass
class InternalProductModel:
    """Canonical product representation used across agents."""

    name: str
    concentration: str
    skin_types: List[str]
    ingredients: List[str]
    benefits: List[str]
    usage_instructions: str
    side_effects: str
    price_currency: str
    price_value: float

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class Question:
    id: str
    category: str
    question: str
    answer: str
    needs_manual_review: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class FAQPage:
    title: str
    product_name: str
    faqs: List[Question]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "product": self.product_name,
            "faqs": [faq.to_dict() for faq in self.faqs],
        }


@dataclass
class ProductPage:
    product_name: str
    short_summary: str
    price: Dict[str, Any]
    concentration: str
    skin_type: List[str]
    ingredients: List[str]
    sections: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ComparisonItem:
    feature: str
    product_a_value: str
    product_b_value: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ComparisonPage:
    left_product: Dict[str, Any]
    right_product: Dict[str, Any]
    ingredient_comparison: Dict[str, List[str]]
    benefit_comparison: Dict[str, List[str]]
    price_comparison: str
    recommendation_hint: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


