"""
Question Generator Agent
Generates categorized user questions from product data.
"""
import json
from typing import List, Dict, Any
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from content_system.models import InternalProductModel

load_dotenv()


def _question_generator_prompt(product_data: str) -> str:
    """Generate prompt for question generation."""
    return f"""
    You are the QuestionGeneratorAgent in a multi-agent content generation system.

Your task:
Generate at least **15 user questions** about the product using ONLY the fields in the provided product_model.
DO NOT add new facts. DO NOT assume properties the data does not explicitly give.

Your output must be a JSON array of questions.
Each question must include:
- id: unique string (q1, q2, …)
- category: one of:
  ["Informational", "Usage", "Safety", "Ingredients", "Purchase", "Efficacy", "Compatibility", "Comparison", "Storage"]
- question: the question text
- can_auto_answer: boolean  
    true → question can be answered directly from product_model fields  
    false → question requires external knowledge
- needs_manual_review: boolean  
- answer: ONLY included if can_auto_answer=true.  
  Use ONLY the product_model. No invention.
- priority: integer (10 = most relevant)

Rules:
1. Use the product data literally. No hallucination.
2. Ensure category coverage (at least 5 categories represented).
3. At least 15 total questions.
4. If a question cannot be reliably answered from the data, set:
    "can_auto_answer": false,
    "answer": null,
    "needs_manual_review": true
5. Keep wording simple and factual.
6. Avoid duplicates.  
7. Do NOT include marketing claims, timelines, clinical effects, guarantees, or advice not supported by the input.

Input product_model:
{{product_model}}

Output format (strict JSON):
[
  {{
    "id": "q1",
    "category": "Informational",
    "question": "What is {{{{product_name}}}}?",
    "can_auto_answer": true,
    "answer": "…",
    "needs_manual_review": false,
    "priority": 10
  }},
  ...
]

    Input product data:
    {product_data}
    """


class QuestionGeneratorAgent:
    """Agent that generates categorized questions about products."""
    
    def __init__(self, llm: ChatGroq = None):
        self.llm = llm or ChatGroq(model="openai/gpt-oss-20b")
    
    def generate_questions(self, product_model: InternalProductModel) -> List[Dict[str, Any]]:
        """Generate at least 15 categorized questions from product data."""
        # Convert product model to dict for prompt
        product_dict = product_model.to_dict()
        product_json = json.dumps(product_dict, indent=2)
        
        # Generate prompt - the function fills {product_data}, but we also need to replace {product_model}
        prompt_template = _question_generator_prompt(product_json)
        # Replace the escaped {product_model} placeholder with actual data
        prompt = prompt_template.replace("{product_model}", product_json)
        
        # Get LLM response
        response = self.llm.invoke(prompt)
        
        # Parse JSON response
        content = response.content if hasattr(response, 'content') else str(response)
        
        # Extract JSON from response (handle markdown code blocks)
        if '```json' in content:
            content = content.split('```json')[1].split('```')[0].strip()
        elif '```' in content:
            content = content.split('```')[1].split('```')[0].strip()
        
        try:
            questions = json.loads(content)
        except json.JSONDecodeError:
            # Fallback: try to extract JSON array
            import re
            json_match = re.search(r'\[.*\]', content, re.DOTALL)
            if json_match:
                questions = json.loads(json_match.group())
            else:
                raise ValueError(f"Could not parse questions from response: {content}")
        
        # Validate we have at least 15 questions
        if len(questions) < 15:
            # Generate additional questions if needed
            additional = self._generate_additional_questions(product_model, 15 - len(questions))
            questions.extend(additional)
        
        return questions
    
    def _generate_additional_questions(self, product_model: InternalProductModel, count: int) -> List[Dict[str, Any]]:
        """Generate additional questions to meet minimum count (fallback)."""
        if count <= 0:
            return []
        
        # Simple rule-based fallback questions
        additional = []
        base_id = 16  # Start after expected 15 questions
        
        if product_model.ingredients:
            additional.append({
                "id": f"q{base_id}",
                "category": "Ingredients",
                "question": f"Are there any allergens in {product_model.name}?",
                "can_auto_answer": False,
                "answer": None,
                "needs_manual_review": True,
                "priority": 7
            })
        
        return additional[:count]

