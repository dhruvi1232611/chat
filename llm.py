from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv


#model initialization
load_dotenv()
back=HuggingFaceEndpoint(
    repo_id='openai/gpt-oss-120b',
    task='text-generation',
    streaming=False,
    max_new_tokens=1500,
    timeout=120,
    temperature=0,
    top_p=1,
)
model=ChatHuggingFace(llm=back)
