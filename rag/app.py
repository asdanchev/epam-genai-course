import streamlit as st

from src.rag import RAGEngine

st.set_page_config(
    page_title="AI Methodologist",
    page_icon="📚",
    layout="wide"
)


@st.cache_resource
def get_engine():
    return RAGEngine()


rag = get_engine()

st.title("AI Methodologist")
st.caption(
    "RAG-based educational assistant for Kazakhstan"
)

with st.sidebar:
    st.header("System information")
    st.metric("Indexed chunks", rag.db.count())

    st.markdown("""
    **Technology stack**
    - Python
    - PostgreSQL + pgvector
    - OpenAI Embeddings
    - OpenAI LLM
    - Streamlit
    """)

    top_k = st.slider(
        "Retrieved chunks",
        min_value=1,
        max_value=10,
        value=5
    )

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()


def show_sources(sources):
    with st.expander("Retrieved sources"):
        for index, source in enumerate(sources, start=1):
            metadata = source["metadata"]

            st.markdown(
                f"**[{index}] Order No. "
                f"{metadata['order_number']}**"
            )

            st.caption(
                f"Chunk: {metadata['chunk_index']} | "
                f"Cosine similarity: "
                f"{source['similarity']:.4f}"
            )

            st.markdown(
                f"[Official document]"
                f"({metadata['source_url']})"
            )

            st.text(source["content"])
            st.divider()


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            show_sources(message["sources"])


if question := st.chat_input("Ask about educational regulations..."):
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching educational documents..."):
                result = rag.ask(question, top_k=top_k)

            st.markdown(result["answer"])
            show_sources(result["sources"])

            st.session_state.messages.append({
                "role": "assistant",
                "content": result["answer"],
                "sources": result["sources"]
            })

        except Exception:
            st.error("Unable to process the request.")
