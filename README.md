# Smart Notes AI

Smart Notes AI is an AI-powered study assistant that helps students transform course documents into structured revision materials.

The application allows users to upload a PDF or paste notes, then generate summaries, revision sheets, QCM quizzes, flashcards, and ask questions about the document using a RAG pipeline.

## Project Overview

Students often spend a lot of time reading long course documents, extracting key ideas, preparing revision sheets, and creating practice questions.

Smart Notes AI simplifies this process by using AI to analyze study documents and generate useful learning resources automatically.

The goal of this project is to make revision faster, more organized, and easier to understand.

## Features

- Upload a PDF course document
- Paste text notes manually
- Extract text from PDF files
- Generate a clear summary
- Generate a structured revision sheet
- Extract important concepts and definitions
- Generate QCM questions with correct answers
- Generate flashcards for active recall
- Ask questions about the uploaded document
- Retrieve answers based only on the document content
- Export generated revision content

## Technologies Used

- Python
- Streamlit
- PyMuPDF
- Sentence Transformers
- FAISS
- Groq API
- python-dotenv

## How It Works

The project uses a Retrieval-Augmented Generation pipeline.

1. The user uploads a PDF or pastes notes.
2. The text is extracted from the document.
3. The text is split into smaller chunks.
4. Each chunk is converted into embeddings using Sentence Transformers.
5. The embeddings are stored in a FAISS vector index.
6. When the user asks a question, the most relevant chunks are retrieved.
7. The retrieved context is sent to the LLM through Groq API.
8. The assistant generates an answer based only on the uploaded document.

This approach helps reduce hallucination because the assistant uses the document content as the main source of information.

## Project Structure

```bash
smart-notes-ai/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── pdf_reader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── llm_utils.py
│   └── prompts.py
│
├── data/
│   └── uploaded_files/
│
└── outputs/
    └── revision_sheets/
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Berradaimane/smart-notes-ai.git
cd smart-notes-ai
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

For Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the root folder and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Do not upload the `.env` file to GitHub.

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```


## Example Use Cases

- Summarizing course PDFs
- Creating revision sheets before exams
- Generating QCM questions for practice
- Creating flashcards from lecture notes
- Asking questions about a specific document
- Helping students understand long or complex lessons

## Future Improvements

- Add OCR support for scanned PDFs
- Add support for Word and PowerPoint files
- Export revision sheets as PDF
- Save user sessions
- Add multilingual support for French, English, and Arabic
- Add spaced repetition for flashcards
- Improve the evaluation of RAG answers
- Add user authentication and history

## Disclaimer

This project is designed for educational and study support purposes.  
The generated content should be reviewed and verified by the user.

## Author

Imane Berrada  
AI Engineering Student — ENIAD Berkane  
GitHub: https://github.com/Berradaimane