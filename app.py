import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()


if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY not found in .env")

llm = ChatGroq(
    model= "llama-3.3-70b-versatile",
    temperature= 0.7
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful AI assistant."),
        MessagesPlaceholder(variable_name= "chat_history"),
        ("human", "{question}")
    ]
)
parser = StrOutputParser()


chain = prompt | llm | parser




def get_response(question: str, chat_history) -> str:
    try:
        chat_history.append(
            HumanMessage(content=question)
        )
        response = chain.invoke({
            "question": question,
            "chat_history": chat_history
        })
        chat_history.append(
            AIMessage(content= response)
        )

        return response

    except Exception as e:
        return f"Error: {e}"



if __name__ == "__main__":

    chat_history = []

    print(
        "The Chatbot has started, and to exit conversation type 'exit' or 'quit' or 'bye' ."
    )

    while True:
        question = input("You: ")

        if question.lower() in ["exit", "quit", "bye"]:
            print("GoodBye")
            break

        print(
            f"Bot: {get_response(question, chat_history)}\n"
        )