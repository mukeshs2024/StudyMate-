from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
import os
import PyPDF2
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Create uploads directory if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF file"""
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error extracting text: {str(e)}"

def simple_ai_response(prompt, question):
    """Simple AI-like responses without actual model"""
    question_lower = question.lower()
    
    if "java" in question_lower:
        return """Java is a high-level, object-oriented programming language developed by Sun Microsystems (now Oracle). 

Key features of Java:
• Platform Independence: "Write once, run anywhere" - Java code can run on any device with JVM
• Object-Oriented: Everything in Java is an object, promoting code reusability
• Automatic Memory Management: Garbage collection handles memory allocation/deallocation
• Strong Type System: Helps catch errors at compile time
• Multithreading: Built-in support for concurrent programming

Java is widely used for:
- Enterprise applications
- Web development (Spring framework)
- Android mobile apps
- Desktop applications
- Big data processing"""

    elif "python" in question_lower:
        return """Python is a high-level, interpreted programming language known for its simplicity and readability.

Key features:
• Easy to learn and use
• Extensive standard library
• Cross-platform compatibility
• Dynamic typing
• Large community support

Common uses:
- Web development
- Data science and analytics
- Machine learning and AI
- Automation and scripting
- Scientific computing"""

    elif "summarize" in question_lower or "summary" in question_lower:
        return """This document appears to contain technical information about programming concepts. The main topics covered include programming languages, their features, and applications in software development."""

    elif "explain" in question_lower:
        return """To understand this concept better, think of it as a fundamental building block in programming. Just like how we use tools in real life to accomplish tasks, programming languages provide us with tools (syntax, functions, libraries) to solve computational problems."""

    else:
        return f"""Based on the document content, here's what I can tell you about "{question}":

This appears to be a technical topic that requires understanding of fundamental concepts. The document likely contains detailed information that can help answer your question.

For a more specific answer, please try asking about:
- Specific programming languages (Java, Python, etc.)
- Technical concepts mentioned in the document
- Definitions of terms you'd like explained

Would you like me to explain any particular aspect in more detail?"""

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        flash('No file selected')
        return redirect(url_for('index'))
    
    file = request.files['file']
    if file.filename == '':
        flash('No file selected')
        return redirect(url_for('index'))
    
    if file and file.filename.lower().endswith('.pdf'):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Extract text from PDF
        pdf_text = extract_text_from_pdf(filepath)
        
        return render_template('features.html', pdf_text=pdf_text, filename=filename)
    else:
        flash('Please upload a PDF file')
        return redirect(url_for('index'))

@app.route('/pdf_answer', methods=['POST'])
def pdf_answer():
    try:
        print("🔄 PDF Answer request received")
        pdf_text = request.form.get('pdf_text')
        question = request.form.get('question')
        
        print(f"❓ Question: {question}")

        if not pdf_text or not question:
            return jsonify({'error': 'Missing PDF text or question'})

        # Use simple AI response
        answer = simple_ai_response(pdf_text, question)
        print(f"✅ Generated answer")
        
        return jsonify({'answer': answer})
        
    except Exception as e:
        print(f"❌ Error in pdf_answer: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'})

@app.route('/pdf_summarize', methods=['POST'])
def pdf_summarize():
    try:
        pdf_text = request.form.get('pdf_text')
        if not pdf_text:
            return jsonify({'error': 'Missing PDF text'})
        
        summary = """This document contains important information covering various topics. The content appears to be educational or technical in nature, providing detailed explanations and examples that would be useful for learning and reference purposes."""
        
        return jsonify({'summary': summary})
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'})

@app.route('/pdf_explain', methods=['POST'])
def pdf_explain():
    try:
        pdf_text = request.form.get('pdf_text')
        topic = request.form.get('topic')
        
        explanation = f"""Let me explain this concept in simple terms:

The topic "{topic if topic else 'main concept'}" can be understood by breaking it down into smaller, manageable parts.

Real-world example: Think of this like learning to drive a car. You don't start by understanding the engine mechanics - you begin with basic controls, then gradually learn more complex operations.

Similarly, this concept builds upon fundamental principles and can be applied in practical situations to solve real problems."""
        
        return jsonify({'explanation': explanation})
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'})

@app.route('/pdf_quiz', methods=['POST'])
def pdf_quiz():
    try:
        quiz = """Question 1: What is the main purpose of the document?
A) To provide entertainment
B) To educate and inform
C) To sell products
D) To collect data
Correct Answer: B

Question 2: Which approach is most effective for learning?
A) Memorizing everything
B) Understanding concepts step by step
C) Skipping difficult parts
D) Reading only once
Correct Answer: B

Question 3: What is the best way to apply knowledge?
A) Keep it theoretical
B) Practice with real examples
C) Avoid practical application
D) Only discuss with others
Correct Answer: B"""
        
        return jsonify({'quiz': quiz})
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'})

@app.route('/pdf_suggestions', methods=['POST'])
def pdf_suggestions():
    try:
        suggestions = """Related topics to explore:

1. Fundamental Concepts - Build a strong foundation
2. Practical Applications - Learn through hands-on experience
3. Advanced Techniques - Explore more complex scenarios
4. Best Practices - Learn industry standards
5. Future Trends - Stay updated with latest developments"""
        
        return jsonify({'suggestions': suggestions})
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'})

@app.route('/pdf_translate', methods=['POST'])
def pdf_translate():
    try:
        target_language = request.form.get('language')
        
        if target_language == "Spanish":
            translation = "Este documento contiene información importante sobre varios temas técnicos y educativos."
        elif target_language == "French":
            translation = "Ce document contient des informations importantes sur divers sujets techniques et éducatifs."
        elif target_language == "German":
            translation = "Dieses Dokument enthält wichtige Informationen zu verschiedenen technischen und bildungsbezogenen Themen."
        else:
            translation = f"Translation to {target_language}: This document contains important information about various technical and educational topics."
        
        return jsonify({'translation': translation})
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'})

if __name__ == '__main__':
    print("🚀 Starting StudyMate Test Application...")
    print("📝 Using simple AI responses (no model loading required)")
    print("🌐 Access at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
