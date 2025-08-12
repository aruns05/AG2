import os
from autogen import ConversableAgent, LLMConfig
from dotenv import load_dotenv
from typing import Any
#import vertexai
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from tools.rag_methods import add, sub,context_retrieval_tool
#from tools.search_tools import search_all_corpora

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

llm_config  = LLMConfig(
    model="gemini-2.0-flash",
    api_key=GOOGLE_API_KEY,
    api_type="google"
)

my_ust_agent = ConversableAgent(
    name="my_ust_agent",
    system_message="""
     You are a  agent who depending upon the user input. Based on the user input it calls the
     required function to perform the task and returns the result.
     Return the result in following format
     {
         "output": "The output of the function",
     }
    """,
       
    llm_config=llm_config,   # Pass the LLM configuration, 
    functions=[add, sub,context_retrieval_tool]
)

response = my_ust_agent.run(
    message="What is the credit card act, limit the output to 3 lines?",
    max_turns=2,  # Limit conversation length
    user_input=False,  # Allow user to provide input
    response_format="text",  # Format of the response
    max_consecutive_auto_reply=1,

)


#print(response.process().contexts.context)  # Print the response content
op =response.process()  # Print the response
#print(op.contexts.context)  # Print the response content
print(op.contexts.context['output'])  # Print the response content