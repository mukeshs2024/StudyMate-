// Global variables
const pdfText = document.getElementById('pdf-text').value;
const loadingOverlay = document.getElementById('loading-overlay');

// Utility functions
function showLoading() {
    loadingOverlay.style.display = 'flex';
}

function hideLoading() {
    loadingOverlay.style.display = 'none';
}

function showResult(resultId, content) {
    const resultBox = document.getElementById(resultId);
    const resultContent = resultBox.querySelector('.result-content');
    resultContent.textContent = content;
    resultBox.style.display = 'block';
    resultBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function showError(message) {
    alert('Error: ' + message);
}

// API call function
async function makeAPICall(endpoint, data) {
    try {
        showLoading();
        const formData = new FormData();
        formData.append('pdf_text', pdfText);
        
        // Add additional data based on endpoint
        for (const [key, value] of Object.entries(data)) {
            formData.append(key, value);
        }

        const response = await fetch(endpoint, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const result = await response.json();
        return result;
    } catch (error) {
        console.error('API call error:', error);
        throw error;
    } finally {
        hideLoading();
    }
}

// Feature functions
async function askQuestion() {
    const questionInput = document.getElementById('question-input');
    const question = questionInput.value.trim();
    
    if (!question) {
        showError('Please enter a question');
        return;
    }

    try {
        const result = await makeAPICall('/pdf_answer', { question: question });
        
        if (result.error) {
            showError(result.error);
        } else {
            showResult('answer-result', result.answer);
        }
    } catch (error) {
        showError('Failed to get answer. Please try again.');
    }
}

async function summarizePDF() {
    try {
        const result = await makeAPICall('/pdf_summarize', {});
        
        if (result.error) {
            showError(result.error);
        } else {
            showResult('summary-result', result.summary);
        }
    } catch (error) {
        showError('Failed to generate summary. Please try again.');
    }
}

async function explainConcept() {
    const explainInput = document.getElementById('explain-input');
    const topic = explainInput.value.trim();
    
    try {
        const result = await makeAPICall('/pdf_explain', { topic: topic });
        
        if (result.error) {
            showError(result.error);
        } else {
            showResult('explain-result', result.explanation);
        }
    } catch (error) {
        showError('Failed to generate explanation. Please try again.');
    }
}

async function generateQuiz() {
    try {
        const result = await makeAPICall('/pdf_quiz', {});
        
        if (result.error) {
            showError(result.error);
        } else {
            showResult('quiz-result', result.quiz);
        }
    } catch (error) {
        showError('Failed to generate quiz. Please try again.');
    }
}

async function getSuggestions() {
    try {
        const result = await makeAPICall('/pdf_suggestions', {});
        
        if (result.error) {
            showError(result.error);
        } else {
            showResult('suggestions-result', result.suggestions);
        }
    } catch (error) {
        showError('Failed to get suggestions. Please try again.');
    }
}

async function translatePDF() {
    const languageSelect = document.getElementById('language-select');
    const language = languageSelect.value;
    
    if (!language) {
        showError('Please select a target language');
        return;
    }

    try {
        const result = await makeAPICall('/pdf_translate', { language: language });
        
        if (result.error) {
            showError(result.error);
        } else {
            showResult('translate-result', result.translation);
        }
    } catch (error) {
        showError('Failed to translate content. Please try again.');
    }
}

// Event listeners
document.addEventListener('DOMContentLoaded', function() {
    // Add enter key support for input fields
    const questionInput = document.getElementById('question-input');
    if (questionInput) {
        questionInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                askQuestion();
            }
        });
    }

    const explainInput = document.getElementById('explain-input');
    if (explainInput) {
        explainInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                explainConcept();
            }
        });
    }

    // Add loading states to buttons
    const buttons = document.querySelectorAll('.feature-btn');
    buttons.forEach(button => {
        button.addEventListener('click', function() {
            // Add visual feedback
            this.style.transform = 'scale(0.95)';
            setTimeout(() => {
                this.style.transform = '';
            }, 150);
        });
    });
});

// Copy to clipboard functionality
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        // Show success message
        const toast = document.createElement('div');
        toast.textContent = 'Copied to clipboard!';
        toast.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: #28a745;
            color: white;
            padding: 10px 20px;
            border-radius: 5px;
            z-index: 1001;
            animation: slideIn 0.3s ease;
        `;
        document.body.appendChild(toast);
        
        setTimeout(() => {
            toast.remove();
        }, 3000);
    }).catch(function(err) {
        console.error('Could not copy text: ', err);
    });
}

// Add copy buttons to result boxes
document.addEventListener('DOMContentLoaded', function() {
    const resultBoxes = document.querySelectorAll('.result-box');
    resultBoxes.forEach(box => {
        const copyBtn = document.createElement('button');
        copyBtn.innerHTML = '<i class="fas fa-copy"></i> Copy';
        copyBtn.className = 'copy-btn';
        copyBtn.style.cssText = `
            position: absolute;
            top: 10px;
            right: 10px;
            background: #667eea;
            color: white;
            border: none;
            padding: 5px 10px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 0.8rem;
        `;
        
        box.style.position = 'relative';
        box.appendChild(copyBtn);
        
        copyBtn.addEventListener('click', function() {
            const content = box.querySelector('.result-content').textContent;
            copyToClipboard(content);
        });
    });
});

// Add CSS animation for toast
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
`;
document.head.appendChild(style);
