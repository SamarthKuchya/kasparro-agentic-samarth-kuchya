"""
FAQ Page Assembly Agent
Assembles FAQ pages from questions and product data.
"""
from typing import List, Dict, Any
from content_system.models import InternalProductModel, FAQPage, Question
from templates.page_templates import FAQPageTemplate


class FAQPageAgent:
    """Agent that assembles FAQ pages."""
    
    def __init__(self):
        self.template = FAQPageTemplate()
    
    def assemble_page(self, product: InternalProductModel, questions: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Assemble FAQ page from product and questions."""
        # Sort questions by priority (highest first)
        sorted_questions = sorted(questions, key=lambda q: q.get('priority', 0), reverse=True)
        
        # Collect FAQ items, prioritizing auto-answerable questions
        faq_items = []
        seen_ids = set()
        
        # First pass: add auto-answerable questions
        for q in sorted_questions:
            if len(faq_items) >= 5:
                break
            q_id = q.get('id', '')
            if q_id in seen_ids:
                continue
            if q.get('can_auto_answer', False) and q.get('answer'):
                faq_items.append(Question(
                    id=q_id,
                    category=q.get('category', ''),
                    question=q.get('question', ''),
                    answer=q.get('answer', ''),
                    needs_manual_review=q.get('needs_manual_review', False)
                ))
                seen_ids.add(q_id)
        
        # Second pass: fill remaining slots if needed
        if len(faq_items) < 5:
            for q in sorted_questions:
                if len(faq_items) >= 5:
                    break
                q_id = q.get('id', '')
                if q_id not in seen_ids:
                    faq_items.append(Question(
                        id=q_id,
                        category=q.get('category', ''),
                        question=q.get('question', ''),
                        answer=q.get('answer', 'This information requires manual review.'),
                        needs_manual_review=True
                    ))
                    seen_ids.add(q_id)
        
        # Create FAQ page with exactly 5 FAQs
        faq_page = FAQPage(
            title=f"Frequently Asked Questions - {product.name}",
            product_name=product.name,
            faqs=faq_items[:5]
        )
        
        # Prepare and render template
        return self.template.render({
            "title": faq_page.title,
            "product_name": faq_page.product_name,
            "meta_description": f"Common questions and answers about {product.name}",
            "faqs": [faq.to_dict() for faq in faq_page.faqs]
        })

