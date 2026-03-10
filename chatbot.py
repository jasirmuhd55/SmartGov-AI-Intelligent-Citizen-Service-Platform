from groq import Groq 

client = Groq(
    api_key = "enter the api key here"
)

def ask_chatbot(question):

    completion = client.chat.completions.create(

        model="llama-3.1-8b-instant",

        messages=[
            {
                "role":"system",
                "content":
                """
                You are an AI assistant for an E-Governance portal.
                Help citizens with questions about:

                digital identity
                document verification
                filing complaints
                complaint tracking
                government services

                Provide clear and short answers.
                """
            },

            {
                "role":"user",
                "content":question
            }

        ]

    )

    return completion.choices[0].message.content