from langchain_community.llms import Ollama
import streamlit as st 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Creating my prompts
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant, please respond to the question asked"),
        ("user","Question:{question}")
    ]
)

# streamlit title
st.title("My ChatAI")
input_text = st.text_input("What's in your mind today?")

#Ollama gemma model 
llm = Ollama(model="gemma2:latest")
output_parser = StrOutputParser()
chain =  prompt|llm|output_parser
if input_text:
    st.write(chain.invoke({"question":input_text}))