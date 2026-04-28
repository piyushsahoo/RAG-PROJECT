from dotenv import load_dotenv

load_dotenv()
# from langchain.chat_models import init_chat_model
# model = init_chat_model("gpt-4.1")
# res = model.invoke("what is cricket ?")
# print(res.content)

# from langchain_openai import ChatOpenAI
# model = ChatOpenAI(model="gpt-5")
# res = model.invoke("what is cricket ?")
# print(res.content)

# from langchain.chat_models import init_chat_model
# model = init_chat_model("google_genai:gemini-2.5-flash-lite")
# # from langchain_google_genai import ChatGoogleGenerativeAI
# # model = ChatGoogleGenerativeAI(model = "google_genai:gemini-2.5-flash-lite")
# res = model.invoke("what is football ?")
# print(res)

# from langchain.chat_models import init_chat_model 
# from langchain_groq import ChatGroq
# model = ChatGroq(model = "openai/gpt-oss-120b")
# # model = init_chat_model("groq:openai/gpt-oss-120b")
# res = model.invoke("paragraph about ML")
# print(res.content)


from langchain_mistralai import ChatMistralAI
model = ChatMistralAI(model = "mistral-small-2506",temperature=0.9,max_tokens=20)
res = model.invoke("How to make butter chicken?")
print(res.content)
