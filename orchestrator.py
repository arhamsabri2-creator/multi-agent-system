import openai
from agents.research_agent import research
from agents.writer_agent import write
from agents.editor_agent import edit
from agents.headline_agent import generate_headlines

def run(topic):
    try:
        print("\n--- Research Agent is working ---")
        research_notes = research(topic)
        print(research_notes)
    except Exception as e:
        print(f"Research Agent failed: {e}")
        return None, None

    try:
        print("\n--- Writer Agent is working ---")
        draft = write(research_notes)
        print(draft)
    except Exception as e:
        print(f"Writer Agent failed: {e}")
        return None, None

    try:
        print("\n--- Editor Agent is working ---")
        final_article = edit(draft)
        print(final_article)
    except Exception as e:
        print(f"Editor Agent failed: {e}")
        return None, None

    try:
        print("\n--- Headline Agent is working ---")
        headlines = generate_headlines(final_article)
        print(headlines)
    except Exception as e:
        print(f"Headline Agent failed: {e}")
        return None, None

    return final_article, headlines