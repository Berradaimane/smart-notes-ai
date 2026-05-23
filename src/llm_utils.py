
import os
from groq import Groq
from dotenv import load_dotenv

from src.prompts import (
    SUMMARY_PROMPT,
    REVISION_SHEET_PROMPT,
    QCM_PROMPT,
    FLASHCARDS_PROMPT,
    RAG_CHAT_PROMPT,
    KEY_CONCEPTS_PROMPT,
)

load_dotenv()


client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "llama-3.1-8b-instant"
MAX_TOKENS = 2048


def _call_llm(prompt: str, max_tokens: int = MAX_TOKENS) -> str:
    """
    Envoie un prompt à Groq et retourne la réponse texte.
    """
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=max_tokens,
        messages=[
            {"role": "user", "content": prompt}
        ],
    )
    return response.choices[0].message.content




def generate_summary(text: str) -> str:
    prompt = SUMMARY_PROMPT.format(text=text[:8000])
    return _call_llm(prompt)


def generate_revision_sheet(text: str) -> str:
    prompt = REVISION_SHEET_PROMPT.format(text=text[:8000])
    return _call_llm(prompt, max_tokens=2048)


def generate_qcm(text: str, num_questions: int = 5) -> str:
    prompt = QCM_PROMPT.format(text=text[:8000], num_questions=num_questions)
    return _call_llm(prompt, max_tokens=2048)


def generate_flashcards(text: str, num_cards: int = 8) -> str:
    prompt = FLASHCARDS_PROMPT.format(text=text[:8000], num_cards=num_cards)
    return _call_llm(prompt, max_tokens=2048)


def generate_key_concepts(text: str) -> str:
    prompt = KEY_CONCEPTS_PROMPT.format(text=text[:8000])
    return _call_llm(prompt)


def answer_question(question: str, context_chunks: list[str]) -> str:
    """RAG : répond uniquement à partir des chunks récupérés."""
    context = "\n\n---\n\n".join(context_chunks)
    prompt = RAG_CHAT_PROMPT.format(context=context, question=question)
    return _call_llm(prompt)
