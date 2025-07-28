#!/usr/bin/env python3
"""
Test script for PDF Outline Extractor
Creates a sample PDF and tests the extraction functionality
"""

import os
import json
import tempfile
from pathlib import Path
import sys

# Add the directory containing the main script to the path
sys.path.insert(0, '.')

try:
    from pdf_outline_extractor import PDFOutlineExtractor
    print("✅ Successfully imported PDFOutlineExtractor")
except ImportError as e:
    print(f"❌ Failed to import PDFOutlineExtractor: {e}")
    sys.exit(1)

def create_sample_pdf():
    """Create a sample PDF for testing (requires reportlab)"""
    try:
        from reportlab.lib.pagesizes import letter # type: ignore
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer# type: ignore
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle# type: ignore
        from reportlab.lib.units import inch# type: ignore
        
        # Create temporary PDF
        temp_pdf = tempfile.NamedTemporaryFile(suffix='.pdf', delete=False)
        
        # Create document
        doc = SimpleDocTemplate(temp_pdf.name, pagesize=letter)
        styles = getSampleStyleSheet()
        
        # Custom styles for headings
        h1_style = ParagraphStyle(
            'CustomH1',
            parent=styles['Heading1'],
            fontSize=18,
            spaceAfter=12,
            spaceBefore=12
        )
        
        h2_style = ParagraphStyle(
            'CustomH2', 
            parent=styles['Heading2'],
            fontSize=14,
            spaceAfter=8,
            spaceBefore=8
        )
        
        h3_style = ParagraphStyle(
            'CustomH3',
            parent=styles['Heading3'], 
            fontSize=12,
            spaceAfter=6,
            spaceBefore=6
        )
        
        # Create content
        content = []
        
        # Title
        title = Paragraph("Sample Document for Testing", styles['Title'])
        content.append(title)
        content.append(Spacer(1, 0.5*inch))
        
        # Chapter 1
        content.append(Paragraph("1. Introduction", h1_style))
        content.append(Paragraph("This is the introduction section with some sample text.", styles['Normal']))
        content.append(Spacer(1, 0.2*inch))
        
        content.append(Paragraph("1.1 Overview", h2_style))
        content.append(Paragraph("Overview subsection with more content.", styles['Normal']))
        
        content.append(Paragraph("1.1.1 Background", h3_style))
        content.append(Paragraph("Background information goes here.", styles['Normal']))
        
        content.append(Paragraph("1.2 Objectives", h2_style))
        content.append(Paragraph("Objectives subsection content.", styles['Normal']))
        
        # Chapter 2
        content.append(Paragraph("2. Methodology", h1_style))
        content.append(Paragraph("Methodology section content.", styles['Normal']))
        
        content.append(Paragraph("2.1 Data Collection", h2_style))
        content.append(Paragraph("Data collection methods.", styles['Normal']))
        
        content.append(Paragraph("2.2 Analysis", h2_style))
        content.append(Paragraph("Analysis techniques.", styles['Normal']))
        
        # Chapter 3
        content.append(Paragraph("3. Results", h1_style))
        content.append(Paragraph("Results section content.", styles['Normal']))
        
        # Build PDF
        doc.build(content)
        
        return temp_pdf.name
        
    except ImportError:
        print("⚠️  reportlab not installed. Cannot create sample PDF.")
        print("Install with: pip install reportlab")
        return None

def test_extractor():
    """Test the PDF outline extractor"""
    print("\n🧪 Testing PDF Outline Extractor...")
    
    # Create sample PDF
    sample_pdf = create_sample_pdf()
    if not sample_pdf:
        print("❌ Cannot test without sample PDF")
        return False
        
    try:
        # Initialize extractor
        extractor = PDFOutlineExtractor(max_pages=10)
        
        # Extract outline
        print(f"📖 Extracting outline from {sample_pdf}")
        outline = extractor.extract_outline(sample_pdf)
        
        # Display results
        print(f"\n📋 Extraction Results:")
        print(f"Title: {outline.get('title', 'No title found')}")
        print(f"Headings found: {len(outline.get('headings', []))}")
        
        if outline.get('headings'):
            print("\n📑 Heading Structure:")
            for heading in outline['headings']:
                indent = "  " * (int(heading['level'][1]) - 1)
                print(f"{indent}{heading['level']}: {heading['text']} (page {heading['page']})")
        
        # Save test output
        output_file = 'test_output.json'
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(outline, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Test output saved to {output_file}")
        
        # Clean up
        os.unlink(sample_pdf)
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        if sample_pdf and os.path.exists(sample_pdf):
            os.unlink(sample_pdf)
        return False

def test_dependencies():
    """Test that all required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    dependencies = [
        ('PyPDF2', 'PyPDF2'),
        ('pdfplumber', 'pdfplumber'),
        ('pathlib', 'pathlib'),
        ('argparse', 'argparse'),
        ('logging', 'logging')
    ]
    
    missing_deps = []
    
    for name, module in dependencies:
        try:
            __import__(module)
            print(f"✅ {name}")
        except ImportError:
            print(f"❌ {name} - MISSING")
            missing_deps.append(name)
    
    if missing_deps:
        print(f"\n⚠️  Missing dependencies: {', '.join(missing_deps)}")
        print("Install with: pip install " + " ".join(missing_deps))
        return False
    
    print("✅ All dependencies available")
    return True

def test_directories():
    """Test directory creation and access"""
    print("\n📁 Testing directory structure...")
    
    test_dirs = ['sample_dataset/pdfs', 'sample_dataset/output']
    
    for dir_path in test_dirs:
        try:
            Path(dir_path).mkdir(parents=True, exist_ok=True)
            if os.access(dir_path, os.R_OK | os.W_OK):
                print(f"✅ {dir_path} - accessible")
            else:
                print(f"❌ {dir_path} - not accessible")
                return False
        except Exception as e:
            print(f"❌ {dir_path} - error: {e}")
            return False
    
    return True

def main():
    """Run all tests"""
    print("🚀 PDF Outline Extractor - Test Suite")
    print("=" * 50)
    
    tests = [
        ("Dependencies", test_dependencies),
        ("Directory Structure", test_directories),
        ("Extraction Functionality", test_extractor)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n📝 Running {test_name} test...")
        result = test_func()
        results.append((test_name, result))
        
        if result:
            print(f"✅ {test_name} - PASSED")
        else:
            print(f"❌ {test_name} - FAILED")
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Summary:")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"  {test_name}: {status}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Tool is ready to use.")
        return 0
    else:
        print("⚠️  Some tests failed. Please resolve issues before using the tool.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
