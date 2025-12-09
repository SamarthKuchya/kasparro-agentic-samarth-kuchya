"""
Orchestrator
Coordinates all agents to produce the three required pages.
"""
import json
from typing import Dict, Any
from parsers.product_parser import ProductParser
from agents.question_generator_agent import QuestionGeneratorAgent
from agents.faq_page_agent import FAQPageAgent
from agents.product_page_agent import ProductPageAgent
from agents.comparison_page_agent import ComparisonPageAgent
from agents.fictional_product_generator import FictionalProductGenerator
from content_system.models import InternalProductModel


class ContentSystemOrchestrator:
    """Main orchestrator for the modular agentic content system."""
    
    def __init__(self):
        self.parser = ProductParser()
        self.question_generator = QuestionGeneratorAgent()
        self.faq_agent = FAQPageAgent()
        self.product_agent = ProductPageAgent()
        self.comparison_agent = ComparisonPageAgent()
        self.fictional_generator = FictionalProductGenerator()
    
    def process(self, product_data_path: str) -> Dict[str, Any]:
        """
        Process product data and generate all three pages.
        
        Returns:
            Dictionary with 'faq_page', 'product_page', and 'comparison_page'
        """
        # Step 1: Parse product data
        print("Step 1: Parsing product data...")
        product = self.parser.parse_from_json(product_data_path)
        print(f"[OK] Parsed product: {product.name}")
        
        # Step 2: Generate questions
        print("Step 2: Generating categorized questions...")
        questions = self.question_generator.generate_questions(product)
        print(f"[OK] Generated {len(questions)} questions across {len(set(q.get('category', '') for q in questions))} categories")
        
        # Step 3: Assemble FAQ page
        print("Step 3: Assembling FAQ page...")
        faq_page = self.faq_agent.assemble_page(product, questions)
        print(f"[OK] FAQ page assembled with {len(faq_page.get('faqs', []))} Q&As")
        
        # Step 4: Assemble Product page
        print("Step 4: Assembling Product Description page...")
        product_page = self.product_agent.assemble_page(product)
        print(f"[OK] Product page assembled")
        
        # Step 5: Generate fictional Product B
        print("Step 5: Generating fictional Product B...")
        product_b = self.fictional_generator.generate_product_b()
        print(f"[OK] Generated {product_b.name}")
        
        # Step 6: Assemble Comparison page
        print("Step 6: Assembling Comparison page...")
        comparison_page = self.comparison_agent.assemble_page(product, product_b)
        print(f"[OK] Comparison page assembled")
        
        return {
            "faq_page": faq_page,
            "product_page": product_page,
            "comparison_page": comparison_page,
            "metadata": {
                "source_product": product.name,
                "questions_generated": len(questions),
                "categories_covered": list(set(q.get('category', '') for q in questions))
            }
        }
    
    def save_output(self, output: Dict[str, Any], output_dir: str = "output") -> Dict[str, str]:
        """
        Save all pages as clean JSON files.
        
        Returns:
            Dictionary mapping page types to file paths
        """
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        file_paths = {}
        
        # Save FAQ page
        faq_path = os.path.join(output_dir, "faq_page.json")
        with open(faq_path, 'w', encoding='utf-8') as f:
            json.dump(output['faq_page'], f, indent=2, ensure_ascii=False)
        file_paths['faq'] = faq_path
        print(f"[OK] Saved FAQ page to {faq_path}")
        
        # Save Product page
        product_path = os.path.join(output_dir, "product_page.json")
        with open(product_path, 'w', encoding='utf-8') as f:
            json.dump(output['product_page'], f, indent=2, ensure_ascii=False)
        file_paths['product'] = product_path
        print(f"[OK] Saved Product page to {product_path}")
        
        # Save Comparison page
        comparison_path = os.path.join(output_dir, "comparison_page.json")
        with open(comparison_path, 'w', encoding='utf-8') as f:
            json.dump(output['comparison_page'], f, indent=2, ensure_ascii=False)
        file_paths['comparison'] = comparison_path
        print(f"[OK] Saved Comparison page to {comparison_path}")
        
        # Save combined output
        combined_path = os.path.join(output_dir, "all_pages.json")
        with open(combined_path, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, ensure_ascii=False)
        file_paths['combined'] = combined_path
        print(f"[OK] Saved combined output to {combined_path}")
        
        return file_paths

