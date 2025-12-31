from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

#Load AI model from Ollama
llm = OllamaLLM(model="mistral") # Change model to "llama3" or another if needed

# Initialize memory
chat_history = ChatMessageHistory() # Stores user-AI conversation history

# Define AI chat prompt
prompt = PromptTemplate(
    input_variables=["chat_history", "question"],
    template="Previous conversations: {chat_history}\nUser question: {question}\nAI:"
)

#Function to run AI chat with memory
def run_chain(question):
    # Retrieve chat history manually
    chat_history_test = "\n".join([f"{msg.type.capitalize()}: {msg.content}" for msg in chat_history.messages])

    # Run the AI response generation
    response = llm.invoke(prompt.format(chat_history=chat_history_test, question=question))

    # Store new user input and AI response in memory
    chat_history.add_user_message(question)
    chat_history.add_ai_message(response)

    return response


# Interactive CLI Chatbot
print("\n AI Chatbot with Memory")
print("Type 'exit' to stop the conversation.\n")

while True:
    user_input = input("\n You: ")
    if user_input.lower() == 'exit':
        print("Goodbye!")
        break
    ai_response = run_chain(user_input)
    print(f"\n AI: {ai_response}")