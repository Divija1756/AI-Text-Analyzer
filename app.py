import streamlit as st

from main import analyze_text

st.set_page_config(page_title="AI Text Analyzer")
st.title("AI Text Analyzer")
st.write("Type or paste some text, then click Analyze.")

# The text area starts empty. The user fills it in before analyzing.
text = st.text_area("Enter text", height=200, placeholder="Type something here...")

if st.button("Analyze"):
    # Always use the existing analyzer. Empty text returns zeros.
    result = analyze_text(text)

    # An empty box, or a box with only spaces, has nothing useful to count.
    if text.strip() == "":
        st.info("Please enter some text before clicking Analyze.")
    else:
        st.subheader("Results")
        st.write("**Word count:**", result["word_count"])
        st.write("**Character count:**", result["character_count"])
        st.write("**Average word length:**", result["average_word_length"])
