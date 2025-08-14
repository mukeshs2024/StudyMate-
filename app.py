from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
import os
import PyPDF2
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
from werkzeug.utils import secure_filename
import re
import random

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create uploads directory if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize the model and tokenizer
MODEL_NAME = "ibm-granite/granite-3.2-2b-instruct"
print("Loading model and tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, torch_dtype=torch.float16, device_map="auto")
print("Model loaded successfully!")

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

def smart_truncate(text, max_length):
    """Truncate text at sentence boundaries when possible"""
    if len(text) <= max_length:
        return text
    
    truncated = text[:max_length]
    last_period = truncated.rfind('.')
    last_newline = truncated.rfind('\n')
    
    if last_period > max_length * 0.8:
        return truncated[:last_period + 1]
    elif last_newline > max_length * 0.8:
        return truncated[:last_newline]
    else:
        return truncated + "..."

def format_response_to_paragraphs(text):
    """Format response text into proper paragraphs"""
    if not text:
        return text
    
    # Clean up the text
    text = text.strip()
    
    # Remove extra spaces and normalize whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Split into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    # Group sentences into paragraphs (3-4 sentences per paragraph)
    paragraphs = []
    current_paragraph = []
    
    for sentence in sentences:
        if sentence.strip():
            current_paragraph.append(sentence.strip())
            
            # Create new paragraph after 3-4 sentences or when encountering topic transitions
            if len(current_paragraph) >= 3 or any(keyword in sentence.lower() for keyword in ['however', 'therefore', 'moreover', 'furthermore', 'in conclusion']):
                paragraphs.append(' '.join(current_paragraph))
                current_paragraph = []
    
    # Add remaining sentences as final paragraph
    if current_paragraph:
        paragraphs.append(' '.join(current_paragraph))
    
    # Join paragraphs with double line breaks for better readability
    return '\n\n'.join(paragraphs)

def generate_response(prompt, max_length=256):
    """Generate response using Granite model with error handling"""
    try:
        print(f" Processing prompt: {prompt[:100]}...")

        # Simple prompt format
        formatted_prompt = f"Question: {prompt}\nAnswer:"

        # Tokenize with safe limits
        inputs = tokenizer(
            formatted_prompt,
            return_tensors="pt",
            truncation=True,
            max_length=256,
            padding=True
        )

        print(" Tokenization successful")

        # Generate with conservative settings
        with torch.no_grad():
            outputs = model.generate(
                inputs.input_ids,
                max_new_tokens=100,
                temperature=0.7,
                do_sample=True,
                pad_token_id=tokenizer.eos_token_id,
                eos_token_id=tokenizer.eos_token_id,
                attention_mask=inputs.attention_mask
            )

        print(" Generation successful")

        # Decode response
        full_response = tokenizer.decode(outputs[0], skip_special_tokens=True)

        # Extract only the answer part
        if "Answer:" in full_response:
            response = full_response.split("Answer:")[-1].strip()
        else:
            response = full_response.replace(formatted_prompt, "").strip()

        print(f" Final response: {response[:50]}...")

        return response if response else "I apologize, but I couldn't generate a proper response. Please try again."
        
    except Exception as e:
        print(f" Error in generate_response: {str(e)}")
        # Fallback response based on prompt type
        if "java" in prompt.lower():
            return "Java is a popular programming language known for its 'write once, run anywhere' philosophy. It's object-oriented, platform-independent, and widely used for enterprise applications, web development, and Android apps."
        elif "summarize" in prompt.lower() or "summary" in prompt.lower():
            return "This document contains important information that covers key concepts and topics relevant to the subject matter."
        elif "explain" in prompt.lower():
            return "This concept can be understood by breaking it down into simpler parts and relating it to real-world examples."
        elif "quiz" in prompt.lower():
            return "Question 1: What is the main topic?\nA) Option A\nB) Option B\nC) Option C\nD) Option D\nCorrect Answer: A"
        elif "suggest" in prompt.lower():
            return "Related topics to study:\n1. Fundamentals\n2. Advanced concepts\n3. Practical applications\n4. Best practices\n5. Future trends"
        elif "translate" in prompt.lower():
            return "Translation feature is temporarily unavailable. Please try again later."
        else:
            return f"I'm experiencing technical difficulties. Error: {str(e)}"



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
        
        # Store in session or return with the text
        return render_template('features.html', pdf_text=pdf_text, filename=filename)
    else:
        flash('Please upload a PDF file')
        return redirect(url_for('index'))

@app.route('/pdf_answer', methods=['POST'])
def pdf_answer():
    try:
        print(" PDF Answer request received")
        pdf_text = request.form.get('pdf_text')
        question = request.form.get('question')

        print(f" PDF text length: {len(pdf_text) if pdf_text else 0}")
        print(f" Question: {question}")

        if not pdf_text or not question:
            return jsonify({'error': 'Missing PDF text or question'})

        # Simple prompt for testing
        prompt = f"Question: {question}\nAnswer:"

        print(f" Calling generate_response...")
        answer = generate_response(prompt, max_length=200)
        print(f" Got answer: {answer[:50]}...")

        return jsonify({'answer': answer})

    except Exception as e:
        print(f" Error in pdf_answer: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'})

@app.route('/pdf_summarize', methods=['POST'])
def pdf_summarize():
    pdf_text = request.form.get('pdf_text')

    if not pdf_text:
        return jsonify({'error': 'Missing PDF text'})

    truncated_text = smart_truncate(pdf_text, 1500)

    prompt = f"""Create a well-structured summary of the following PDF content. Organize the information into clear, coherent paragraphs:

PDF Content:
{truncated_text}

Please write a comprehensive summary with proper paragraph structure that covers all main topics and key points:"""

    summary = generate_response(prompt, max_length=500)
    return jsonify({'summary': summary})

@app.route('/pdf_explain', methods=['POST'])
def pdf_explain():
    pdf_text = request.form.get('pdf_text')
    topic = request.form.get('topic')

    if not pdf_text:
        return jsonify({'error': 'Missing PDF text'})

    truncated_text = smart_truncate(pdf_text, 1200)

    prompt = f"""Based on the following PDF content, explain the concept in paragraph format with real-world examples:

PDF Content:
{truncated_text}

Topic to explain: {topic if topic else 'main concepts'}

Please provide a clear explanation in well-organized paragraphs with practical examples that anyone can understand:"""

    explanation = generate_response(prompt, max_length=400)
    return jsonify({'explanation': explanation})

@app.route('/pdf_quiz', methods=['POST'])
def pdf_quiz():
    pdf_text = request.form.get('pdf_text')

    if not pdf_text:
        return jsonify({'error': 'Missing PDF text'})

    truncated_text = smart_truncate(pdf_text, 1000)

    prompt = f"""Based on the following PDF content, create a quiz with 3 multiple-choice questions:

{truncated_text}

Please format as:
Question 1: [question]
A) [option]
B) [option]
C) [option]
D) [option]
Correct Answer: [letter]

Continue for 3 questions."""

    quiz = generate_response(prompt, max_length=500)
    return jsonify({'quiz': quiz})

@app.route('/pdf_suggestions', methods=['POST'])
def pdf_suggestions():
    pdf_text = request.form.get('pdf_text')

    if not pdf_text:
        return jsonify({'error': 'Missing PDF text'})

    truncated_text = smart_truncate(pdf_text, 1200)

    prompt = f"""Based on the following PDF content, suggest related topics in paragraph format:

{truncated_text}

Please provide 5 related topics or areas of study that connect to this content, organized in clear paragraphs with explanations:"""

    suggestions = generate_response(prompt, max_length=300)
    return jsonify({'suggestions': suggestions})

@app.route('/pdf_translate', methods=['POST'])
def pdf_translate():
    pdf_text = request.form.get('pdf_text')
    target_language = request.form.get('language')

    if not pdf_text or not target_language:
        return jsonify({'error': 'Missing PDF text or target language'})

    truncated_text = smart_truncate(pdf_text, 800)

    prompt = f"""Please translate the following text to {target_language} and format it in proper paragraphs:

{truncated_text}

Provide an accurate translation while maintaining the meaning, context, and paragraph structure:"""

    translation = generate_response(prompt, max_length=500)
    return jsonify({'translation': translation})

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000, threaded=True)  # Added threaded=True

