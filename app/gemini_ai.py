from groq import Groq

# 🔑 Replace with your Groq API key
client = Groq(api_key="my api")

def get_ai_insights(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "You are a business analytics expert. Provide clear, structured business insights."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {e}"