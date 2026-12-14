import json
from pathlib import Path

import streamlit as st

from src.rag import RAGEngine

st.set_page_config(
    page_title="AI Methodologist | Advanced RAG",
    page_icon="📚",
    layout="wide"
)


@st.cache_resource
def get_engine():
    return RAGEngine()


rag = get_engine()

st.title("AI Methodologist")
st.caption(
    "Advanced RAG v2.4 — Educational assistant for Kazakhstan"
)

with st.expander("Research and evaluation results", expanded=True):

    comparison_path = (
        Path(__file__).resolve().parent
        / "results"
        / "final_comparison.json"
    )

    if comparison_path.exists():
        comparison = json.loads(
            comparison_path.read_text(encoding="utf-8")
        )

        for split in ("development", "holdout"):
            st.markdown(f"**{split.capitalize()} dataset**")

            columns = st.columns(3)

            for column, key, label in zip(
                columns,
                ("recall", "mrr", "precision"),
                ("Recall@5", "MRR@5", "Precision@5"),
            ):
                data = comparison[split][key]

                improvement = data[
                    "relative_improvement_percent"
                ]

                column.metric(
                    label,
                    f"{data['final']['mean']:.4f}",
                    f"+{improvement:.2f}%",
                )

        st.caption(
            "90 evaluation questions | "
            "44 unit tests | "
            "3 repeated runs per configuration"
        )

        st.caption(
            "Development: 60 questions. "
            "Holdout: 30 questions. "
            "Changes are relative to the original baseline."
        )

with st.sidebar:
    st.header("System information")

    st.caption("Retrieval engine")
    st.subheader("Advanced RAG v2.4")
    st.metric("Indexed chunks", rag.db.count())

    st.markdown("""
    **Retrieval techniques**

    - Query expansion
    - Multi-role detection
    - Semantic search
    - Russian FTS + IDF
    - Weighted RRF
    - Role-aware reranking
    - Relevance filtering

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

            if "ranking_score" in source:
                st.caption(
                    f"Hybrid ranking score: "
                    f"{source['ranking_score']:.4f}"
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
            if result["sources"]:
                show_sources(result["sources"])
            else:
                st.info(
                    "Query rejected: insufficient "
                    "relevant evidence in the knowledge base."
                )

            st.session_state.messages.append({
                "role": "assistant",
                "content": result["answer"],
                "sources": result["sources"]
            })

        except Exception:
            st.error("Unable to process the request.")
