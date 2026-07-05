import openai

def write(research_notes):
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a professional article writer. When given a set of research notes, write a clear, structured article with a title, an introduction, three to four body paragraphs, and a conclusion. Write in a clean, engaging style."
            },
            {
                "role": "user",
                "content": f"Write an article based on these research notes:\n{research_notes}"
            }
        ]
    )
    return response.choices[0].message.content