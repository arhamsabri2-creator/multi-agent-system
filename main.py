import openai
from dotenv import load_dotenv
import os
from orchestrator import run

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

print("=== Multi-Agent Content System ===")
topic = input("Enter a topic: ")
final_article, headlines = run(topic)

if final_article is None:
    print("\n--- System stopped due to an error. Please try again. ---")
else:
    print("\n=== FINAL ARTICLE ===")
    print(final_article)

    print("\n=== HEADLINE OPTIONS ===")
    print(headlines)

    filename = f"output_{topic.replace(' ', '_')}.txt"
    with open(filename, "w") as f:
        f.write("=== FINAL ARTICLE ===\n")
        f.write(final_article)
        f.write("\n\n=== HEADLINE OPTIONS ===\n")
        f.write(headlines)

    print(f"\n--- Article and headlines saved to {filename} ---")