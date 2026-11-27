
import streamlit as st
from llm import generate_answer

# Page configuration
st.set_page_config(
    page_title="Employee Handbook AI",
    page_icon="📘",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    .stApp {
        background-color: #101114;
        color: #ffffff;
    }

    h1 {
        color: #ffffff;
        font-size: 32px !important;
    }

    .subtitle {
        color: #999999;
        font-size: 15px;
        margin-bottom: 25px;
    }

    [data-testid="stChatMessage"] {
        background-color: #1c1d22;
        border: 1px solid #303139;
        border-radius: 12px;
        padding: 12px;
    }

    [data-testid="stSidebar"] {
        background-color: #17181c;
    }

    .stChatInput textarea {
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:
    st.title("📘 Handbook AI")

    st.markdown("---")

    st.markdown("### About")

    st.write(
        "An AI-powered assistant that answers "
        "questions using your Employee Handbook."
    )

    st.markdown("---")

    st.markdown("### Capabilities")

    st.write("📄 PDF document processing")
    st.write("🔍 Semantic search")
    st.write("🧠 Context-aware answers")
    st.write("💬 Interactive chatbot")

    st.markdown("---")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# Main interface
st.title("Employee Handbook Assistant")

st.markdown(
    '<p class="subtitle">'
    'Ask anything about employee policies, benefits and regulations.'
    '</p>',
    unsafe_allow_html=True
)


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Welcome message
if not st.session_state.messages:
    st.info(
        "👋 Welcome! Ask me anything about your Employee Handbook."
    )

    st.markdown("### Try asking")

    st.markdown("""
    - What health benefits do employees receive?
    - Does the company provide free transportation?
    - What are the sick leave policies?
    - What is the workers compensation policy?
    """)


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
question = st.chat_input("Ask a question about the handbook...")


if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Searching handbook and generating answer..."):

            try:
                answer = generate_answer(question)

                if not answer:
                    answer = "I couldn't generate an answer. Please try again."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                st.error(f"Something went wrong: {e}")
