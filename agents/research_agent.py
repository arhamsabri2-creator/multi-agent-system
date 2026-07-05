import openai
from tavily import TavilyClient
import os

def research(topic):
    tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    
    search_results = tavily.search(query=topic, max_results=5)
    
    raw_facts = ""
    for result in search_results["results"]:
        raw_facts += f"- {result['content']}\n"
    
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a research specialist. You will be given raw search results from the internet. Organise them into 7 to 10 clear, specific, factual bullet points. Only return the bullet points. No introduction, no conclusion."
            },
            {
                "role": "user",
                "content": f"Here are the raw search results about {topic}:\n{raw_facts}"
            }
        ]
    )
    return response.choices[0].message.content