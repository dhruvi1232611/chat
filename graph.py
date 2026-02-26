from langgraph.graph import StateGraph,END
from typing import TypedDict
from vector_store import ret,chain
from langgraph.checkpoint.memory import MemorySaver
import wikipedia as wiki
from youtube_transcript_api import YouTubeTranscriptApi
from youtubesearchpython import VideosSearch
import re
memory_saver=MemorySaver()

class Graph(TypedDict):
    question: str
    context: str
    history: list
    image:list
    page:list
    response: str

def clean_text(text):
    text = re.sub(r"\[.*?\]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def get_youtube_transcript(query, max_videos=5, max_chars=2000):
    try:
        # 🔎 smarter search query
        search_query = f"{query} explanation lecture tutorial"

        search = VideosSearch(search_query, limit=max_videos)
        results = search.result()["result"]

        for video in results:
            video_id = video["id"]

            try:
                transcript = YouTubeTranscriptApi.get_transcript(video_id)

                text = " ".join([t["text"] for t in transcript])

                text = clean_text(text)

                # skip bad transcripts
                if len(text) < 200:
                    continue

                return text[:max_chars]

            except:
                continue   # try next video

        return ""

    except Exception:
        return ""

def retrieve(state: Graph):
    """
        Retrieve relevant content for RAG chatbot from:
        1. Your vector store (`ret.invoke`) for documents
        2. Wikipedia summary for the topic
        3. Optional YouTube transcript if video ID is provided in state
        """
    docs = ret.invoke(state['question'])
    text=[]
    image=[]
    pages=set()
    history=state.get('history',[]).copy()
    for d in docs:
        pages.add(d.metadata.get("page"))

        if d.metadata.get("image_path"):
            image.append(d.metadata["image_path"])
        else:
            text.append(d.page_content)
    history.append({
        "role": "user",
        "content": state["question"]
    })

    # fetch images from same pages
    for p in pages:
        imgs = ret.vectorstore.similarity_search(
            query=f"figure page {p}",
            k=5
        )
        for d in imgs:
            if d.metadata.get("image_path"):
                image.append(d.metadata["image_path"])

    #wikipedia
    try:
        wiki_summary=wiki.summary(state['question'],sentences=5)
        text.append(wiki_summary)
    except wiki.DisambiguationError as e:
        wiki_summary=wiki.summary(e.options[0],sentences=5)
        text.append(wiki_summary)
    except Exception:
        text.append("Sorry, No content found")

    yt_text = get_youtube_transcript(state["question"])
    if yt_text:
        text.append(yt_text)
    context="\n".join(text)[:5000]
    return {
        "context":context,
        "image": list(set(image)),
        "page": list(pages),
        "history": history
    }

def generate(state:Graph):
    answer = chain.invoke({
        'question':state['question'],
        'context':state['context'],
        'history':state['history']
    })

    history = state["history"].copy()

    history.append({
        "role":"assistant",
        "content":answer
    })
    return {
        'response':answer,
        'image':state['image'],
        'page':state['page'],
        'history':history
    }


graph=StateGraph(Graph)
graph.add_node("retrieve",retrieve)
graph.add_node("generate",generate)
graph.set_entry_point("retrieve")
graph.add_edge("retrieve","generate")
graph.add_edge("generate",END)
#compiling
app=graph.compile(checkpointer=memory_saver)
