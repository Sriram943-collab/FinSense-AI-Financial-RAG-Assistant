import streamlit as st
import os
import tempfile
import logging


logging.getLogger("torch").setLevel(logging.ERROR)



# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(

    page_title="FinSense AI Financial Intelligence Assistant",

    page_icon="📊",

    layout="wide"

)



# ==================================================
# CUSTOM UI
# ==================================================

st.markdown(
"""

<style>

.stApp {

background:linear-gradient(
135deg,
#0f2027,
#203a43,
#2c5364
);

color:white;

}


.main-title {

font-size:45px;

font-weight:800;

text-align:center;

color:#00E5FF;

}


.subtitle {

font-size:20px;

text-align:center;

color:#E0E0E0;

}


.answer-box {

background:#111827;

padding:25px;

border-radius:15px;

border:1px solid #00E5FF;

}

</style>

""",

unsafe_allow_html=True

)



# ==================================================
# HEADER
# ==================================================

st.markdown(

"<div class='main-title'>📊 FinSense AI Financial Intelligence Assistant</div>",

unsafe_allow_html=True

)


st.markdown(

"<div class='subtitle'>Advanced RAG Financial Document Analysis System</div>",

unsafe_allow_html=True

)


st.write("---")



# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:


    st.title("⚙️ Configuration")


    api_key = st.text_input(

        "Enter Gemini API Key",

        type="password"

    )


    uploaded_files = st.file_uploader(

        "Upload Financial Reports",

        type="pdf",

        accept_multiple_files=True

    )


    process_button = st.button(

        "🚀 Process Documents"

    )



# ==================================================
# SESSION STATE FIX
# ==================================================

if "rag_chain" not in st.session_state:

    st.session_state["rag_chain"] = None


if "ready" not in st.session_state:

    st.session_state["ready"] = False



# ==================================================
# PROCESS DOCUMENT
# ==================================================

if process_button:


    if not api_key:


        st.error(

            "Please enter Gemini API key"

        )


    elif not uploaded_files:


        st.error(

            "Please upload PDF file"

        )


    else:


        try:


            from langchain_community.document_loaders import PyPDFLoader


            from langchain_text_splitters import RecursiveCharacterTextSplitter


            from langchain_huggingface import HuggingFaceEmbeddings


            from langchain_chroma import Chroma


            from langchain_google_genai import ChatGoogleGenerativeAI


            from langchain_core.prompts import ChatPromptTemplate


            from langchain.chains.combine_documents import create_stuff_documents_chain


            from langchain.chains import create_retrieval_chain



            os.environ["GOOGLE_API_KEY"]=api_key



            with st.spinner(

                "Building Financial Intelligence Engine..."

            ):


                documents=[]



                for pdf in uploaded_files:


                    temp=tempfile.NamedTemporaryFile(

                        delete=False,

                        suffix=".pdf"

                    )


                    temp.write(

                        pdf.read()

                    )


                    temp.close()



                    loader=PyPDFLoader(

                        temp.name

                    )


                    documents.extend(

                        loader.load()

                    )



                st.success(

                    f"Loaded {len(documents)} pages"

                )



                documents=[

                    d for d in documents

                    if len(d.page_content)>100

                ]



                splitter=RecursiveCharacterTextSplitter(

                    chunk_size=1500,

                    chunk_overlap=150

                )



                chunks=splitter.split_documents(

                    documents

                )



                st.info(

                    f"Generated {len(chunks)} chunks"

                )



                embeddings=HuggingFaceEmbeddings(

                    model_name="BAAI/bge-small-en-v1.5"

                )



                vectorstore=Chroma.from_documents(

                    chunks,

                    embeddings

                )



                retriever=vectorstore.as_retriever(

                    search_kwargs={

                        "k":3

                    }

                )



                llm=ChatGoogleGenerativeAI(

                    model="gemini-2.5-flash-lite",

                    temperature=0

                )



                prompt=ChatPromptTemplate.from_template(

"""

You are FinSense AI,
a professional financial analyst.


Answer only using the provided financial document context.


Provide:

1. Executive Summary

2. Financial Insights

3. Risk Analysis

4. Growth Opportunities

5. Final Recommendation


<context>

{context}

</context>


Question:

{input}

"""

                )



                chain=create_stuff_documents_chain(

                    llm,

                    prompt

                )



                rag=create_retrieval_chain(

                    retriever,

                    chain

                )



                # IMPORTANT FIX

                st.session_state["rag_chain"] = rag

                st.session_state["ready"] = True



            st.success(

                "🚀 FinSense AI Ready"

            )



        except Exception as e:


            st.error(

                str(e)

            )




# ==================================================
# QUESTION ANSWERING
# ==================================================

st.write(

    "## 💬 Ask Financial Questions"

)


question=st.text_input(

    "Enter your question"

)



if st.button(

    "Analyze 📈"

):


    if st.session_state["ready"] == False:


        st.warning(

            "Process documents first"

        )


    else:


        with st.spinner(

            "Analyzing financial report..."

        ):


            answer=st.session_state["rag_chain"].invoke(

                {

                    "input":question

                }

            )



            st.markdown(

                "<div class='answer-box'>",

                unsafe_allow_html=True

            )


            st.write(

                answer["answer"]

            )



            st.markdown(

                "</div>",

                unsafe_allow_html=True

            )



            with st.expander(

                "📚 Retrieved Sources"

            ):


                for source in answer["context"]:


                    st.write(

                        source.metadata

                    )


                    st.write("---")