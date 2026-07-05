import openai

def generate_headlines(article):
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a professional headline writer. When given a finished article, generate exactly 5 different headline options for it. Each headline should have a different angle or tone — one serious, one curious, one bold, one simple, one emotional. Return only the 5 headlines as a numbered list. No explanation, no commentary."
            },
            {
                "role": "user",
                "content": f"Generate 5 headline options for this article:\n{article}"
            }
        ]
    )
    return response.choices[0].message.content