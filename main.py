"""
Main entry point for the Modular Agentic Content Generation System.
"""
from orchestrator import ContentSystemOrchestrator
import os


def main():
    """Run the content generation system."""
    print("=" * 70)
    print("Modular Agentic Content Generation System")
    print("=" * 70)
    print()
    
    # Initialize orchestrator
    orchestrator = ContentSystemOrchestrator()
    
    # Process product data
    product_data_path = "data/raw_product_data.json"
    
    if not os.path.exists(product_data_path):
        print(f"Error: Product data file not found at {product_data_path}")
        return
    
    try:
        # Generate all pages
        output = orchestrator.process(product_data_path)
        
        # Save output as JSON
        print()
        print("Saving output files...")
        file_paths = orchestrator.save_output(output)
        
        print()
        print("=" * 70)
        print("[OK] System completed successfully!")
        print("=" * 70)
        print()
        print("Generated files:")
        for page_type, path in file_paths.items():
            print(f"  - {page_type}: {path}")
        print()
        print(f"Total questions generated: {output['metadata']['questions_generated']}")
        print(f"Categories covered: {', '.join(output['metadata']['categories_covered'])}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
