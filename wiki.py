import wikipedia as wp
from youtube_transcript_api import YouTubeTranscriptApi

def fetch_wiki(topic, sentences=5):
    try:
        return wp.summary(topic, sentences=sentences)
    except wp.DisambiguationError as e:
        return wp.summary(e.options[0], sentences=sentences)
    except:
        return "Sorry, I could not find information on this topic."

def get_transcript(video_id):
    transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
    return " ".join([t['text'] for t in transcript_list])
