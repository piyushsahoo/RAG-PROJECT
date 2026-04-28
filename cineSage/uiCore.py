import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser


# Page title
st.title("🎬 CineSage - Movie Information Extractor")

st.write("Paste a movie description and extract structured movie data.")


# Load model
model = ChatMistralAI(model="mistral-small-2506")


# Movie schema
class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str


# Parser
parser = PydanticOutputParser(pydantic_object=Movie)


# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", """
Extract movie information from the paragraph.

{format_instructions}
"""),
    ("human", "{paragraph}")
])


# Text input
paragraph = st.text_area("Enter Movie Description", height=200)


# Button
if st.button("Extract Movie Info"):

    if paragraph.strip() == "":
        st.warning("Please enter a movie description.")
    else:

        with st.spinner("Extracting movie information..."):

            final_prompt = prompt.invoke({
                "paragraph": paragraph,
                "format_instructions": parser.get_format_instructions()
            })

            res = model.invoke(final_prompt)

            movie = parser.parse(res.content)

        st.success("Extraction Complete!")

        # Structured Display
        st.subheader("🎥 Movie Details")

        st.write("**Title:**", movie.title)
        st.write("**Release Year:**", movie.release_year)
        st.write("**Genre:**", ", ".join(movie.genre))
        st.write("**Director:**", movie.director)
        st.write("**Cast:**", ", ".join(movie.cast))
        st.write("**Rating:**", movie.rating)
        st.write("**Summary:**", movie.summary)

        # JSON Output
        st.subheader("📦 JSON Output")

        st.json(movie.model_dump())
