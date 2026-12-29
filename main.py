import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from prompt import SYSTEM_PROMPT,CHEF_PROMPT
from tools import web_search
from photo_decoder import choose_image_file,build_image_message

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

llm = ChatOpenAI(
    model="openrouter/free",
    api_key=API_KEY, 
    base_url="https://openrouter.ai/api/v1"
)


agent = create_agent(
    model=llm,
    system_prompt=SYSTEM_PROMPT,
    tools=[web_search]
)

path = choose_image_file()



message = build_image_message(path,CHEF_PROMPT)


response = agent.invoke({
    "messages":[message]
})


print(response['messages'][-1].content)




