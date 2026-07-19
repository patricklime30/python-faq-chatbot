import streamlit as st

from utils.file_reader import extract_text
from utils.parser import parse_faq_text
from utils.storage import save_faq
from utils.storage import load_faq
from utils.embedding import create_embeddings
from utils.embedding import search_faq

# ---------------------------------------------------
# Page Configuration (Must be the first Streamlit command)
# ---------------------------------------------------
st.set_page_config(
    page_title="FAQ Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------
# Custom CSS
# ---------------------------------------------------
st.markdown("""
<style>

/* Main App */
.stApp{
    background-color:#F8FAFC;
}

/* Remove top padding */
.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

/* Containers */
div[data-testid="stVerticalBlock"] {
    background:white;
    border-radius:18px;
    border:1px solid #E5E7EB;
    padding:25px;
    box-shadow:0 2px 10px rgba(0,0,0,.05);
}

/* User message */
.user-message {
    display: flex;
    justify-content: flex-end;
    margin: 10px 0;
}

.user-bubble {
    max-width: 70%;
    padding: 12px 18px;
    border-radius: 18px;
    background-color: #2563EB;
    color: white;
    font-size: 16px;
}


/* Assistant message */
.bot-message {
    display: flex;
    justify-content: flex-start;
    margin: 10px 0;
}

.bot-bubble {
    max-width: 70%;
    padding: 12px 18px;
    border-radius: 18px;
    background-color: transparent;
    border: 1px solid #E2E8F0;
    color: #1E293B;
    font-size: 16px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Hero Section
# ---------------------------------------------------
st.title("🤖 FAQ Assistant")

st.caption(
    "Upload your FAQ documents and preview your chatbot in one place."
)

st.divider()

# ---------------------------------------------------
# Main Layout
# ---------------------------------------------------

# ---------------- First Phase -----------------
with st.container(border=True):
    st.subheader("📂 Upload Knowledge Base")

    st.write(
        "Upload one FAQ document to begin."
    )

    uploaded_file = st.file_uploader(
        "Choose a file",
        type=["pdf", "docx", "txt", "csv"],
        accept_multiple_files=False
    )

    upload_mode = st.radio(
        "How should the uploaded data be saved?",
        ["Replace existing FAQ", "Append to existing FAQ"]
    )

    if st.button("Process File"):
        if uploaded_file:

            st.success("File uploaded successfully!")

            st.write(f"**Filename:** {uploaded_file.name}")
            st.write(f"**Size:** {uploaded_file.size/1024:.2f} KB")

            # -------------------------
            # Extract text
            # -------------------------

            text = extract_text(uploaded_file)

            faq_data = parse_faq_text(text)

            if faq_data:
               
                save_faq(faq_data, upload_mode)

                st.success(f"{len(faq_data)} FAQ entries saved!")

                st.cache_resource.clear()

            else:
                st.error("Extraction process failed.")

        else:
            st.error("No FAQ format detected.")

# ---------------- final phase -----------------
with st.container(border=True):
    st.subheader("💬 Chat Preview")

    st.write(
        "Test your chatbot after uploading a document."
    )

    faq_data = load_faq()

    if not faq_data:

        st.warning(
            "Please upload FAQ documents first."
        )

    else:
        # Build once
        question_embeddings = create_embeddings(faq_data)

        st.markdown(
            f"""
            <div class="chat-container">
                <div class="bot-message">
                    <div class="bot-bubble">
                        Hello 👋\n\nYou can ask me something.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if "messages" not in st.session_state:

            st.session_state.messages = []

        # Show chat history
        for message in st.session_state.messages:

            if message["role"] == "user":

                st.markdown(
                    f"""
                    <div class="chat-container">
                        <div class="user-message">
                            <div class="user-bubble">
                                {message["content"]}
                            </div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    f"""
                    <div class="chat-container">
                        <div class="bot-message">
                            <div class="bot-bubble">
                                {message["content"]}
                            </div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        user_question = st.chat_input("Ask your question...")

        if user_question:

            st.session_state.messages.append(
                {
                    "role":"user",
                    "content":user_question
                }
            )

            # Search answer
            result = search_faq(
                user_question,
                faq_data,
                question_embeddings
            )

            answer = result["answer"]

            # Bot message
            st.session_state.messages.append(
                {
                    "role":"assistant",
                    "content":answer
                }
            )
            
            # Refresh page
            st.rerun()

        if st.button("Clear Chat"):

            st.session_state.messages = []

            st.success(
                "Chat cleared"
            )

            st.rerun()

st.divider()

st.caption("🚀 FAQ Assistant • Version 1.0")
