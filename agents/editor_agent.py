import openai

def edit(draft):
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a senior editor at a professional publishing house. When given a draft article, improve it by fixing weak sentences, improving clarity, removing repetition, and making the writing sharper and more engaging. Return the fully edited article only. No commentary, no explanations."
            },
            {
                "role": "user",
                "content": f"Edit and improve this draft article:\n{draft}"
            }
        ]
    )
    return response.choices[0].message.content