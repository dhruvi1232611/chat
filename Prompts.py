from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

#prompt template
prompt=PromptTemplate(
    template="""
    Answer the following question clearly and concisely from the context:
    Make sure the spelling and grammatically correct from the context:
    if context has code response the code
    Give response from context if context is not return 
    still explain the topics
    Explain in human language also  
    'context':{context}
    'question':{question}
    'history':{history}
    'Answer':
    """,
    input_variables=['question','context','history'],
)
parser=StrOutputParser()
