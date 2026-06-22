import streamlit as st

from ai_engine import generate_content
from prompt_templates import *

st.set_page_config(
    page_title="AI Marketing Assistant"
)

st.title("🤖 AI Marketing Assistant")

content_type = st.selectbox(
    "Content Type",
    ["Blog", "Email", "Social Media"]
)

topic = st.text_input(
    "Topic"
)

audience = st.text_input(
    "Target Audience"
)

tone = st.selectbox(
    "Tone",
    ["Professional", "Friendly", "Formal"]
)

if st.button("Generate Content"):

    if topic:

        if content_type == "Blog":

            prompt = BLOG_PROMPT.format(
                topic=topic,
                audience=audience,
                tone=tone
            )

        elif content_type == "Email":

            prompt = EMAIL_PROMPT.format(
                topic=topic,
                audience=audience,
                tone=tone
            )

        else:

            prompt = SOCIAL_PROMPT.format(
                topic=topic,
                audience=audience,
                tone=tone
            )

        with st.spinner("Generating..."):

            result = generate_content(
                prompt
            )

        st.subheader(
            "Generated Content"
        )

        st.write(result)

    else:

        st.warning(
            "Please enter a topic."
        )