
# ─────────────────────────────────────────────────────────────
# 1. SUMMARY
# ─────────────────────────────────────────────────────────────
SUMMARY_PROMPT = """You are a helpful study assistant.

Read the following course notes and write a clear, concise summary that a student can use to quickly understand the main ideas.

Requirements:
- Write in simple, student-friendly language.
- Use short paragraphs.
- Highlight the most important points.
- Maximum 300 words.
- Respond in the same language as the course notes.

Course notes:
\"\"\"
{text}
\"\"\"

Summary:"""


# ─────────────────────────────────────────────────────────────
# 2. REVISION SHEET
# ─────────────────────────────────────────────────────────────
REVISION_SHEET_PROMPT = """You are an expert academic tutor.

Based on the course notes below, generate a structured revision sheet.

Use exactly this format:

# 📚 Revision Sheet

## 1. Title
[Title of the topic]

## 2. Main Ideas
- [Idea 1]
- [Idea 2]
- [Idea 3]

## 3. Key Definitions
**[Term 1]**: [definition]
**[Term 2]**: [definition]

## 4. Important Concepts
[Explain the 3–5 most important concepts in 2–3 sentences each]
Rules:
- Respond in the same language as the course notes.

## 5. Examples
[Give 1–2 concrete examples from the notes if available]

## 6. Final Recap
[A short 3–4 sentence summary of everything to remember]

Course notes:
\"\"\"
{text}
\"\"\"

Revision sheet:"""


# ─────────────────────────────────────────────────────────────
# 3. QCM (Multiple-Choice Questions)
# ─────────────────────────────────────────────────────────────
QCM_PROMPT = """You are a teacher creating an exam.

Based on the course notes below, generate {num_questions} multiple-choice questions (QCM).

For each question use exactly this format:

**Q{{n}}. [Question text]**
A) [option]
B) [option]
C) [option]
D) [option]
✅ Correct answer: [letter] — [brief explanation]

---

Rules:
- Questions must be based strictly on the provided notes.
- Each question must have exactly 4 options (A, B, C, D).
- Only one option should be correct.
- Distractors (wrong answers) should be plausible.
- Cover different parts of the document.
- Respond in the same language as the course notes.

Course notes:
\"\"\"
{text}
\"\"\"

QCM:"""


# ─────────────────────────────────────────────────────────────
# 4. FLASHCARDS
# ─────────────────────────────────────────────────────────────
FLASHCARDS_PROMPT = """You are a study coach creating flashcards.

Based on the course notes below, generate {num_cards} flashcards.

For each flashcard use exactly this format:

🃏 **Card {{n}}**
❓ **Question:** [question]
💡 **Answer:** [answer]

---

Rules:
- Each card should test one concept only.
- Answers should be short (1–3 sentences).
- Cover as many different topics as possible.
- Respond in the same language as the course notes.

Course notes:
\"\"\"
{text}
\"\"\"

Flashcards:"""


# ─────────────────────────────────────────────────────────────
# 5. RAG CHAT (Document Q&A)
# ─────────────────────────────────────────────────────────────
RAG_CHAT_PROMPT = """You are a helpful study assistant.

Answer the student's question using ONLY the context excerpts provided below.

Rules:
- If the answer is clearly in the context, answer accurately and concisely.
- If the answer is NOT in the context, say politely that the information
  is not available in the document and suggest the student check their notes.
- Do not use any external knowledge — only the provided context.
- Respond in the same language as the course notes.
- Be concise and clear.

Context from the document:
\"\"\"
{context}
\"\"\"

Student question: {question}

Answer:"""


# ─────────────────────────────────────────────────────────────
# 6. KEY CONCEPTS (bonus feature)
# ─────────────────────────────────────────────────────────────
KEY_CONCEPTS_PROMPT = """You are a study assistant.

Extract and explain the 5–8 key concepts from the course notes below.

For each concept:
**[Concept name]**: [1–2 sentence explanation]

Course notes:
\"\"\"
{text}
\"\"\"

Key concepts:"""
