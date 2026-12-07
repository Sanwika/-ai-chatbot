
import os
import time
import tiktoken

from dotenv import load_dotenv
from groq import Groq


load_dotenv()


class Chatbot:

    def __init__(self):

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.model = "openai/gpt-oss-120b"

        self.messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Explain everything in simple English."
            }
        ]

        self.conversation_summary = ""

        self.encoding = tiktoken.get_encoding("o200k_base")

    # Count tokens
    def count_tokens(self):

        api_messages = self.get_api_messages()

        total_tokens = 0

        for message in api_messages:
            tokens = self.encoding.encode(message["content"])
            total_tokens += len(tokens)

        return total_tokens

    # Prepare messages for the LLM
    def get_api_messages(self):

        api_messages = self.messages.copy()

        if self.conversation_summary:
            api_messages.insert(
                1,
                {
                    "role": "system",
                    "content": "Summary of earlier conversation: "
                    + self.conversation_summary
                }
            )

        return api_messages

    # Send message and stream response
    def send_message(self, user_message):

        self.messages.append({
            "role": "user",
            "content": user_message
        })

        start_time = time.time()

        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.get_api_messages(),
            stream=True,
            include_reasoning=False
        )

        assistant_message = ""

        print("\nChatbot: ", end="", flush=True)

        for chunk in response:

            if chunk.choices:

                content = chunk.choices[0].delta.content

                if content:
                    print(content, end="", flush=True)
                    assistant_message += content

        print()

        print(
            "Total time:",
            round(time.time() - start_time, 2),
            "seconds"
        )

        self.messages.append({
            "role": "assistant",
            "content": assistant_message
        })

        print(
            "Conversation tokens:",
            self.count_tokens()
        )

        # Summarize older messages
        if len(self.messages) > 10:

            older_messages = self.messages[1:-4]

            self.conversation_summary = self.summarize_conversation(
                older_messages,
                self.conversation_summary
            )

            # Keep only the system message and recent conversation
            self.messages = [
                self.messages[0]
            ] + self.messages[-4:]

            print("\n[Conversation summarized successfully]")


    # Summarize conversation
    def summarize_conversation(
        self,
        older_messages,
        previous_summary=""
    ):

        summary_response = self.client.chat.completions.create(

            model=self.model,

            messages=[
                {
                    "role": "system",
                    "content": (
                        "Summarize the conversation. Preserve important "
                        "facts, preferences, goals and ongoing tasks. "
                        "Use simple English."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        "Previous summary:\n"
                        + previous_summary
                        + "\n\nOlder conversation:\n"
                        + str(older_messages)
                    )
                }
            ],

            stream=False
        )

        return summary_response.choices[0].message.content


    # Main conversation loop
    def run(self):

        print("Streaming Chatbot Started!")

        while True:

            user_message = input("\nYou: ")

            if user_message.lower() == "exit":

                print("Goodbye!")
                break

            self.send_message(user_message)


# Create object and start chatbot
bot = Chatbot()
bot.run()
