

import streamlit as st
from src.pdf_reader import extract_text_from_upload
from src.text_splitter import split_text
from src.vector_store import VectorStore
from src.llm_utils import (
    generate_summary,
    generate_revision_sheet,
    generate_qcm,
    generate_flashcards,
    generate_key_concepts,
    answer_question,
)


st.set_page_config(
    page_title="Smart Notes AI",
    page_icon="📚",
    layout="wide",
)

# Custom CSS
st.markdown("""
<style>
    /* ── General ── */
    .main { padding-top: 1rem; }

    /* ── Hero header ── */
    .hero {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 16px;
        padding: 2.5rem 2rem;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    .hero h1 { font-size: 2.6rem; margin: 0; font-weight: 800; }
    .hero p  { font-size: 1.1rem; margin: 0.5rem 0 0; opacity: 0.9; }

    /* ── Section cards ── */
    .section-card {
        background: #f8f9ff;
        border: 1px solid #e2e6ff;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }
    .section-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #4a4a8a;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    /* ── Feature buttons ── */
    .stButton > button {
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 0.6rem 1rem !important;
        border: 2px solid transparent !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3) !important;
    }

    /* ── Output result box ── */
    .result-box {
        background: white;
        border: 1px solid #e2e6ff;
        border-left: 4px solid #667eea;
        border-radius: 8px;
        padding: 1.5rem;
        margin-top: 1rem;
    }

    /* ── Stats badge ── */
    .stat-badge {
        display: inline-block;
        background: #eef0ff;
        color: #4a4a8a;
        border-radius: 20px;
        padding: 0.2rem 0.8rem;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 0.3rem 0.2rem;
    }

    /* ── Step label ── */
    .step-label {
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #667eea;
        margin-bottom: 0.3rem;
    }

    /* Hide Streamlit default elements */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# Hero Header
st.markdown("""
<div class="hero">
    <h1>📚 Smart Notes AI</h1>
    <p>Upload your course notes · Get summaries, QCM, flashcards & more</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# STEP 1 — Input
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="step-label">Step 1 — Load your document</div>', unsafe_allow_html=True)

input_method = st.radio(
    "Input method",
    ["📄 Upload a PDF", "✏️ Paste text"],
    horizontal=True,
    label_visibility="collapsed",
)

document_text = ""

if input_method == "📄 Upload a PDF":
    uploaded_file = st.file_uploader(
        "Drop your PDF here",
        type=["pdf"],
        help="Text-based PDFs only. Scanned images are not supported.",
        label_visibility="collapsed",
    )
    if uploaded_file:
        with st.spinner("Extracting text..."):
            try:
                document_text = extract_text_from_upload(uploaded_file)
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.markdown(f'<span class="stat-badge">📄 {uploaded_file.name}</span>', unsafe_allow_html=True)
                with col_b:
                    st.markdown(f'<span class="stat-badge">🔤 {len(document_text):,} characters</span>', unsafe_allow_html=True)
                with col_c:
                    st.markdown(f'<span class="stat-badge">📃 ~{len(document_text)//1500} pages</span>', unsafe_allow_html=True)
                with st.expander("👁️ Preview extracted text"):
                    st.text(document_text[:2000] + "..." if len(document_text) > 2000 else document_text)
            except ValueError as e:
                st.error(f"❌ {e}")
            except Exception as e:
                st.error(f"❌ Unexpected error: {e}")
else:
    document_text = st.text_area(
        "Paste your notes",
        height=250,
        placeholder="Paste your course notes, lecture text, or any study material...",
        label_visibility="collapsed",
    )
    if document_text:
        st.markdown(f'<span class="stat-badge">🔤 {len(document_text):,} characters</span>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# Build RAG index
# ─────────────────────────────────────────────────────────────
if "vector_store" not in st.session_state:
    st.session_state.vector_store = VectorStore()
if "last_text_hash" not in st.session_state:
    st.session_state.last_text_hash = ""

if document_text:
    text_hash = str(hash(document_text))
    if text_hash != st.session_state.last_text_hash:
        with st.spinner("Building semantic search index..."):
            chunks = split_text(document_text, chunk_size=500, overlap=50)
            st.session_state.vector_store.build(chunks)
            st.session_state.last_text_hash = text_hash
        st.markdown(
            f'<span class="stat-badge">🔍 {st.session_state.vector_store.chunk_count()} chunks indexed</span>',
            unsafe_allow_html=True
        )

st.divider()

# ─────────────────────────────────────────────────────────────
# STEP 2 — Generate
# ─────────────────────────────────────────────────────────────
if not document_text:
    st.markdown("""
    <div style="text-align:center; padding: 3rem; color: #888;">
        <div style="font-size:3rem">👆</div>
        <div style="font-size:1.1rem; margin-top:0.5rem">Upload a PDF or paste your notes to get started</div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

st.markdown('<div class="step-label">Step 2 — Generate study materials</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    gen_summary = st.button("📝 Summary", use_container_width=True)
with col2:
    gen_sheet = st.button("📋 Revision Sheet", use_container_width=True)
with col3:
    gen_qcm = st.button("❓ QCM", use_container_width=True)
with col4:
    gen_flash = st.button("🃏 Flashcards", use_container_width=True)

# Summary
if gen_summary:
    with st.spinner("✨ Generating summary..."):
        try:
            result = generate_summary(document_text)
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.subheader("📝 Summary")
            st.markdown(result)
            st.markdown('</div>', unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Error: {e}")

# Revision Sheet
if gen_sheet:
    with st.spinner("✨ Generating revision sheet..."):
        try:
            result = generate_revision_sheet(document_text)
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.subheader("📋 Revision Sheet")
            st.markdown(result)
            st.markdown('</div>', unsafe_allow_html=True)
            st.download_button(
                label="⬇️ Download as .txt",
                data=result,
                file_name="revision_sheet.txt",
                mime="text/plain",
            )
        except Exception as e:
            st.error(f"Error: {e}")

# QCM 
if gen_qcm:
    num_q = st.slider("Number of questions", min_value=3, max_value=10, value=5)
    with st.spinner("✨ Generating QCM..."):
        try:
            result = generate_qcm(document_text, num_questions=num_q)
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.subheader("❓ Multiple-Choice Questions")
            st.markdown(result)
            st.markdown('</div>', unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Error: {e}")

# Flashcards
if gen_flash:
    num_cards = st.slider("Number of flashcards", min_value=4, max_value=15, value=8)
    with st.spinner("✨ Generating flashcards..."):
        try:
            result = generate_flashcards(document_text, num_cards=num_cards)
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.subheader("🃏 Flashcards")
            st.markdown(result)
            st.markdown('</div>', unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Error: {e}")

st.divider()

# ─────────────────────────────────────────────────────────────
# STEP 3 — Chat
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="step-label">Step 3 — Chat with your document</div>', unsafe_allow_html=True)
st.caption("Ask any question — answers come only from your uploaded notes.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_question = st.chat_input("Ask something about your document...")

if user_question:
    with st.chat_message("user"):
        st.markdown(user_question)
    st.session_state.chat_history.append({"role": "user", "content": user_question})

    with st.chat_message("assistant"):
        with st.spinner("Searching document..."):
            try:
                relevant_chunks = st.session_state.vector_store.search(user_question, top_k=4)
                answer = answer_question(user_question, relevant_chunks)
                st.markdown(answer)
                st.session_state.chat_history.append({"role": "assistant", "content": answer})
            except Exception as e:
                error_msg = f"Error: {e}"
                st.error(error_msg)

if st.session_state.chat_history:
    if st.button("🗑️ Clear chat"):
        st.session_state.chat_history = []
        st.rerun()