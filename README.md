# StudyMate - AI-Powered PDF Learning Assistant

StudyMate is an intelligent PDF analysis application powered by IBM's Granite 3.2 2B Instruct model. It provides comprehensive learning features to help you understand and interact with PDF documents.

## Features

1. **PDF Q&A** - Ask questions about your PDF content and get accurate answers
2. **PDF Summarization** - Generate concise summaries of your PDF content
3. **PDF Explanation** - Get detailed explanations with real-world examples
4. **Quiz Generation** - Create quizzes based on your PDF content
5. **Topic Suggestions** - Get suggestions for related topics to study
6. **PDF Translation** - Translate PDF content to your preferred language

## Prerequisites

- Python 3.8 or higher
- CUDA-compatible GPU (recommended for better performance)
- At least 8GB RAM
- Internet connection for downloading the model

## Installation

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd StudyMate
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create uploads directory**
   ```bash
   mkdir uploads
   ```

## Usage

1. **Start the application**
   ```bash
   python app.py
   ```

2. **Access the application**
   Open your web browser and go to `http://localhost:5000`

3. **Upload a PDF**
   - Click "Choose PDF File" and select your PDF document
   - Click "Upload & Analyze" to process the document

4. **Use the features**
   - **Ask Questions**: Type your question and click "Ask"
   - **Summarize**: Click "Generate Summary" for a concise overview
   - **Explain**: Enter a topic (optional) and click "Explain" for detailed explanations
   - **Quiz**: Click "Create Quiz" to generate multiple-choice questions
   - **Suggestions**: Click "Get Suggestions" for related study topics
   - **Translate**: Select a language and click "Translate"

## Model Information

This application uses the **IBM Granite 3.2 2B Instruct** model from Hugging Face:
- Model: `ibm-granite/granite-3.2-2b-instruct`
- Size: ~2 billion parameters
- Optimized for instruction following and text generation

## File Structure

```
StudyMate/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── uploads/              # Directory for uploaded PDFs
├── templates/            # HTML templates
│   ├── index.html        # Home page
│   └── features.html     # Features page
└── static/               # Static files
    ├── style.css         # CSS styles
    └── script.js         # JavaScript functionality
```

## Configuration

You can modify the following settings in `app.py`:

- **Model**: Change `MODEL_NAME` to use a different model
- **Upload folder**: Modify `UPLOAD_FOLDER` path
- **File size limit**: Adjust `MAX_CONTENT_LENGTH`
- **Server settings**: Modify host, port, and debug settings

## Troubleshooting

### Common Issues

1. **Model loading errors**
   - Ensure you have sufficient RAM (8GB+)
   - Check internet connection for model download
   - Try using CPU instead of GPU if CUDA issues occur

2. **PDF processing errors**
   - Ensure PDF is not password-protected
   - Check if PDF contains extractable text
   - Try with a different PDF file

3. **Performance issues**
   - Use a GPU for faster inference
   - Reduce PDF size or content length
   - Close other applications to free up memory

### Error Messages

- **"Error extracting text"**: PDF may be corrupted or password-protected
- **"Error generating response"**: Model may be overloaded or out of memory
- **"Missing PDF text"**: PDF upload or processing failed

## Development

To modify or extend the application:

1. **Add new features**: Create new routes in `app.py`
2. **Modify UI**: Edit HTML templates and CSS
3. **Change model**: Update `MODEL_NAME` and adjust prompts
4. **Add languages**: Extend the language options in `features.html`

## Security Notes

- Change the `secret_key` in production
- Implement proper file validation
- Add user authentication for production use
- Consider rate limiting for API endpoints

## License

This project is for educational purposes. Please check the license terms for the Granite model and other dependencies.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review error messages in the console
3. Ensure all dependencies are properly installed
4. Verify system requirements are met
