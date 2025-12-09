# Modular Agentic Content Generation System

A modular, agent-based system for automatically generating product content pages including FAQ, Product Description, and Comparison pages from raw product data.

## 🎯 Overview

This system autonomously processes product data and generates three types of content pages:
- **FAQ Page** - At least 5 categorized Q&As
- **Product Description Page** - Comprehensive product information
- **Comparison Page** - Side-by-side comparison with a fictional product

All outputs are generated as clean, machine-readable JSON files.

## ✨ Features

### Core Capabilities

1. **Product Data Parsing**
   - Converts raw JSON product data into clean internal models
   - Handles multiple data formats and edge cases
   - Extracts and normalizes price, ingredients, benefits, etc.

2. **Intelligent Question Generation**
   - Generates 15+ categorized user questions
   - Categories include: Informational, Usage, Safety, Ingredients, Purchase, Efficacy, Compatibility, Comparison, Storage
   - Auto-answers questions directly from product data
   - Flags questions requiring manual review

3. **Template System**
   - Modular template definitions for each page type
   - Consistent structure and formatting
   - Easy to extend and customize

4. **Reusable Content Logic Blocks**
   - Transform data into formatted copy
   - Price formatting, ingredient descriptions, usage parsing
   - Safety section generation, feature highlighting

5. **Autonomous Page Assembly**
   - FAQ page with 5+ Q&As
   - Complete product description page
   - Comparison page with fictional Product B

6. **Clean JSON Output**
   - Machine-readable JSON format
   - Separate files for each page type
   - Combined output with metadata

## 🏗️ Architecture

The system follows a **modular, non-monolithic architecture** with clear separation of concerns:

```
┌─────────────────┐
│   Orchestrator  │  ← Coordinates all agents
└────────┬────────┘
         │
    ┌────┴────┬──────────────┬──────────────┐
    │         │              │              │
┌───▼───┐ ┌──▼───┐    ┌─────▼─────┐  ┌────▼────┐
│Parser │ │Agent │    │ Templates │  │ Content │
│       │ │System│    │           │  │ Blocks  │
└───────┘ └──────┘    └───────────┘  └─────────┘
```

### Key Components

- **Parsers** - Data transformation and normalization
- **Agents** - Specialized content generation agents
- **Templates** - Page structure definitions
- **Content Blocks** - Reusable content transformation logic
- **Orchestrator** - Coordinates the entire workflow

## 📁 Project Structure

```
kassparo_assignment/
├── agents/                      # Content generation agents
│   ├── question_generator_agent.py    # Generates categorized questions
│   ├── faq_page_agent.py             # Assembles FAQ pages
│   ├── product_page_agent.py          # Assembles product pages
│   ├── comparison_page_agent.py       # Assembles comparison pages
│   └── fictional_product_generator.py # Generates Product B
│
├── parsers/                    # Data parsing modules
│   └── product_parser.py       # Converts raw data to internal models
│
├── templates/                  # Page templates
│   └── page_templates.py      # Template definitions
│
├── content_blocks/             # Reusable content logic
│   └── logic_blocks.py        # Content transformation functions
│
├── content_system/            # Data models
│   └── models.py              # Pydantic/dataclass models
│
├── data/                      # Input data
│   └── raw_product_data.json  # Source product data
│
├── output/                    # Generated content (gitignored)
│   ├── faq_page.json
│   ├── product_page.json
│   ├── comparison_page.json
│   └── all_pages.json
│
├── orchestrator.py            # Main coordination logic
├── main.py                    # Entry point
└── pyproject.toml             # Dependencies
```

## 🚀 Installation

### Prerequisites

- Python 3.9+
- Groq API key (for LLM functionality)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd kassparo_assignment
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # Or using uv:
   uv sync
   ```

3. **Configure environment**
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

## 💻 Usage

### Basic Usage

Run the system with default product data:

```bash
python main.py
```

The system will:
1. Parse product data from `data/raw_product_data.json`
2. Generate 15+ categorized questions
3. Assemble FAQ page (5 Q&As minimum)
4. Assemble Product Description page
5. Generate fictional Product B
6. Assemble Comparison page
7. Save all outputs to `output/` directory

### Output Files

After running, you'll find:

- `output/faq_page.json` - FAQ page with Q&As
- `output/product_page.json` - Complete product description
- `output/comparison_page.json` - Product comparison
- `output/all_pages.json` - Combined output with metadata

### Programmatic Usage

```python
from orchestrator import ContentSystemOrchestrator

# Initialize orchestrator
orchestrator = ContentSystemOrchestrator()

# Process product data
output = orchestrator.process("data/raw_product_data.json")

# Save outputs
file_paths = orchestrator.save_output(output)

# Access generated content
faq_page = output['faq_page']
product_page = output['product_page']
comparison_page = output['comparison_page']
metadata = output['metadata']
```

## 📊 Input Data Format

The system expects product data in JSON format:

```json
{
  "Product Name": "GlowBoost Vitamin C Serum",
  "Concentration": "10% Vitamin C",
  "Skin Type": "Oily, Combination",
  "Key Ingredients": "Vitamin C, Hyaluronic Acid",
  "Benefits": "Brightening, Fades dark spots",
  "How to Use": "Apply 2–3 drops in the morning before sunscreen",
  "Side Effects": "Mild tingling for sensitive skin",
  "Price": "₹699"
}
```

## 📤 Output Format

### FAQ Page Structure

```json
{
  "page_type": "faq",
  "title": "Frequently Asked Questions - [Product Name]",
  "product_name": "[Product Name]",
  "faqs": [
    {
      "id": "q1",
      "category": "Informational",
      "question": "...",
      "answer": "...",
      "needs_manual_review": false
    }
  ],
  "total_questions": 5,
  "categories": ["Informational", "Usage", ...]
}
```

### Product Page Structure

```json
{
  "page_type": "product",
  "product_name": "...",
  "short_summary": "...",
  "price": {
    "currency": "₹",
    "value": 699.0,
    "formatted": "₹699.00"
  },
  "sections": {
    "overview": {...},
    "ingredients": {...},
    "benefits": {...},
    "usage": {...},
    "safety": {...}
  }
}
```

### Comparison Page Structure

```json
{
  "page_type": "comparison",
  "left_product": {...},
  "right_product": {...},
  "comparison_table": [...],
  "ingredient_comparison": {...},
  "benefit_comparison": {...},
  "price_comparison": "...",
  "recommendation_hint": "..."
}
```

## 🔧 Key Components

### Agents

- **QuestionGeneratorAgent** - Uses LLM to generate categorized questions
- **FAQPageAgent** - Assembles FAQ pages from questions
- **ProductPageAgent** - Assembles product description pages
- **ComparisonPageAgent** - Assembles comparison pages
- **FictionalProductGenerator** - Creates structured fictional products

### Content Logic Blocks

Reusable functions for content transformation:
- `format_price()` - Price formatting
- `generate_short_summary()` - Product summaries
- `format_ingredients_list()` - Ingredient formatting
- `generate_usage_section()` - Usage instructions parsing
- `generate_safety_section()` - Safety information
- `generate_key_features()` - Feature highlights

### Templates

- `FAQPageTemplate` - FAQ page structure
- `ProductPageTemplate` - Product page structure
- `ComparisonPageTemplate` - Comparison page structure

## 🧪 Requirements Met

✅ **Parse & Understand Product Data** - Converts raw JSON to clean internal models  
✅ **Generate 15+ Categorized Questions** - 15+ questions across 7+ categories  
✅ **Define Templates** - FAQ, Product, and Comparison templates  
✅ **Reusable Content Logic Blocks** - Modular transformation functions  
✅ **Assemble 3 Pages** - FAQ (5+ Q&As), Product, Comparison  
✅ **Clean JSON Output** - Machine-readable JSON files  

## 📝 Dependencies

- `langchain>=0.3.27` - LLM framework
- `langchain-groq>=0.1.0` - Groq LLM integration
- `pydantic>=2.12.5` - Data validation
- `python-dotenv>=1.2.1` - Environment variables

## 🔒 Environment Variables

- `GROQ_API_KEY` - Required for LLM functionality


**Built with modularity in mind** - Each component can be extended, replaced, or tested independently.

