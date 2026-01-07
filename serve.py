from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
import os
from langserve import add_routes
from dotenv import load_dotenv
load_dotenv()
groq_api_key=os.getenv("GROQ_API_KEY")
model=ChatGroq(model="llama-3.1-8b-instant",groq_api_key=groq_api_key)
##here we create a prompt template with variables
genericTemplate="translate the following  into {language}"

prompt=ChatPromptTemplate.from_messages([("system",genericTemplate),("user","{text}")])
##this iw the string output parser
parser=StrOutputParser()

##create chain
chain=prompt|model|parser

##app definition
app=FastAPI(title="Retrieval App")
add_routes(app, chain,path="/translate")   
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="localhost", port=8000)