from openai import OpenAI
import sys

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="allahuakbar",
)

print("Chat with the local model (type 'quit' to exit)")

while True:
    user_input = input("> ")
    if user_input.lower() == "quit":
        break

    try:
        stream = client.chat.completions.create(
            model="deepseek/deepseek-r1-0528-qwen3-8b",
            messages=[{"role": "user", "content": user_input}],
            stream=True,
            temperature=0.7,
        )

        print("AI: ", end="")
        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                print(chunk.choices[0].delta.content, end="")
                sys.stdout.flush()
        print()

    except Exception as e:
        print(f"An error occurred: {e}")

print("Exiting chat.")
