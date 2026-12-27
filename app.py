import streamlit as st
from ingest import chunk_documents
from vector_store import build_faiss_index, retrieve_top_k
from assistant import generate_answer

st.set_page_config(page_title="AI Document & Career RAG", layout="wide")
st.title("AI Career Intelligence – Multi-Document RAG Assistant")

with st.sidebar:
    st.header("Upload Documents")
    uploaded_files = st.file_uploader(
        "Upload one or more files (PDF, Word, CSV, Excel, TXT)",
        type=["pdf", "docx", "csv", "xlsx", "xls", "txt"],
        accept_multiple_files=True,
    )
    if uploaded_files:
        st.success(f"{len(uploaded_files)} file(s) ready")
        for f in uploaded_files:
            st.caption(f"• {f.name}")

if uploaded_files:
    file_key = tuple((f.name, f.size) for f in uploaded_files)
    if st.session_state.get("file_key") != file_key:
        with st.spinner("Reading, chunking, and indexing all documents..."):
            chunks = chunk_documents(uploaded_files)
            if not chunks:
                st.error("No readable text was found in the uploaded files.")
                st.stop()
            index, stored_chunks = build_faiss_index(chunks)
            st.session_state["file_key"] = file_key
            st.session_state["index"] = index
            st.session_state["chunks"] = stored_chunks

    st.info(
        f"Indexed **{len(st.session_state['chunks'])}** chunks across "
        f"**{len(uploaded_files)}** document(s). Ask anything below!"
    )

    col1, col2 = st.columns([3, 1])
    with col1:
        user_query = st.text_input(
            "Ask a question across your uploaded documents:",
            placeholder="e.g., Which skills develop to become a software engineer?",
        )
    with col2:
        allow_general = st.checkbox("Include general AI knowledge", value=True)

    file_names = [f.name for f in uploaded_files]
    selected_files = st.multiselect(
        "Filter by specific files (optional)",
        options=file_names,
        default=file_names,
    )

    if st.button("Ask Assistant") and user_query:
        with st.spinner("Searching documents & generating answer..."):
            top_chunks = retrieve_top_k(
                user_query,
                st.session_state["index"],
                st.session_state["chunks"],
                k=8,
                min_score=0.25,
                allowed_sources=selected_files if selected_files else None,
            )
            answer = generate_answer(
                user_query,
                top_chunks,
                allow_general_knowledge=allow_general,
            )

        st.markdown("### Answer")
        st.write(answer)

        with st.expander("View Retrieved Source Chunks (RAG Trace)"):
            for i, c in enumerate(top_chunks, 1):
                st.markdown(f"**Chunk {i} (Score: {c['score']:.2f})**")
                st.text(c["text"])
else:
    st.info("Upload one or more PDF, Word, CSV, Excel, or TXT files in the sidebar to begin.")