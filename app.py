import os
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential

# Config
endpoint = "https://models.github.ai/inference"
model = "gpt-4o-mini"
token = os.environ["GITHUB_TOKEN"]

# Client
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

# Conversation history
messages = [
    SystemMessage("You are a helpful assistant.")
]

print("🤖 Chat started! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in {"exit", "quit"}:
        print("👋 Goodbye!")
        break

    # Add user message
    messages.append(UserMessage(user_input))

    # Get response
    response = client.complete(
        model=model,
        messages=messages,
        temperature=1.0,
        top_p=1.0,
        max_tokens=500,
    )

    assistant_reply = response.choices[0].message.content

    print(f"\nAssistant: {assistant_reply}\n")

    # Save assistant reply to history
    messages.append(
        SystemMessage(assistant_reply)
    )
