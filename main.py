import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
import tempfile
from MiniBAAssistant import build_graph

st.set_page_config(
    page_title = "MultiAgent BA System", 
    layout = "centered"
)

st.title("MultiAgent BA System")

uploaded_file = st.file_uploader(
    "Upload Project PDF", 
    type = ["pdf"]
)

if uploaded_file is not None:
    with tempfile.NamedTemporaryFile(
        delete = False, 
        suffix = ".pdf"
    ) as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    loader = PyPDFLoader(tmp_path)
    documents = loader.load()

    pdf_text = "\n".join([doc.page_content for doc in documents])

    if st.button("Generate"):
        graph = build_graph()

        result = graph.invoke(
            {
                "input": pdf_text
            }
        )

        st.subheader("Requirements")
        st.write(result["requirements"])

        st.subheader("User Stories")
        st.write(result["user_stories"])

        st.subheader("Tasks")
        st.write(result["tasks"])