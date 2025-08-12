from fastmcp import FastMCP
#import requests
#import json
#import base64
from dotenv import load_dotenv
from vertexai import rag
import os
import vertexai
#import google.generativeai as genai


#mcp = FastMCP(name ="Jirainteg")

load_dotenv()

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")

# initialize vertexai 
vertexai.init(
    project=PROJECT_ID,
    location=LOCATION
)

#@mcp.tool
def add(a: int, b: int) -> int:
    """Adds two integer numbers together."""
    return a + b

#@mcp.tool
def sub(a: int, b: int) -> int:
    """Subtracts two integer numbers together."""
    return a - b

def context_retrieval_tool(query: str) -> str:
    """Retrieves relevant context for the given query
    
    Args:
        query (str): The query for which to retrieve context.
    Returns:
        str: The retrieved context.
    """
    response = rag.retrieval_query(
        rag_resources=[
            rag.RagResource(
                rag_corpus=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/3458764513820540928",
            )
        ],
        text=query,
        rag_retrieval_config=rag.RagRetrievalConfig(
            top_k=1,  # Return top 1 most relevant chunk
            filter=rag.utils.resources.Filter(vector_distance_threshold=0.5),
        )
    )

    return str(response)


# def create_jira_story(title: str, description: str) -> str:
#     """Creates a JIRA story with the given title and description."""
#     # Simulate creating a JIRA story
#     return f"JIRA story created with title: {title} and description: {description}"

# @mcp.tool
# def create_user_story(summary, description, acceptance_criteria):
#     JIRA_API_TOKEN = "ATATT3xFfGF0Et-hpTurTgwxJk-GgR0lilsTJPlCaJE2Padj9GNKazwpsPzLY17arBu2uZPzqiaCIW6glScC2tX2DIhGXGqoA8JczEU8A_8BamUqdZTyvPq1z_VkvzKt62tvV2sJeEzVAq6e4nS8EoEiNWlshx6XjOQI9FA7gs1zhTMknDA34eQ=FD71A2E9"
#     url = "https://aruns2k8.atlassian.net//rest/api/2/issue"
#     JIRA_EMAIL="arun.s2k8@gmail.com"
    
#     # Jira issue payload
#     user_story = {
#         "fields": {
#             "project": {
#                 "key": "SCRUM"  # Replace with your Jira project key
#             },
#             "summary": summary,
#             "description": description,
#             "issuetype": {
#                 "name": "Story"  # Ensure "Story" is a valid issue type in your Jira instance
#             },
#             #"customfield_12345": acceptance_criteria  # Replace with the actual custom field ID for acceptance criteria
#         }
#     }
    
#     credentials = f"{JIRA_EMAIL}:{JIRA_API_TOKEN}"
#     encoded_credentials = base64.b64encode(credentials.encode()).decode()

#     headers = {
#         "Authorization": f"Basic {encoded_credentials}",
#         "Content-Type": "application/json"
#     }
    
#     # Make the POST request
#     response = requests.post(url, headers=headers, data=json.dumps(user_story))
#     print("response.status_code", response.status_code)
#     # Check response status
#     if response.status_code == 201:
#         print("User story created successfully!")
#         return response.json()
#     else:
#         print(f"Failed to create user story: {response.status_code}, {response.text}")
#         return None

# # @mcp.tool
# # def get_user_stories(self):
# #         url = f"{self.base_url}/rest/api/2/search"
# #         query = {
# #             "jql": "issuetype = 'User Story'",
# #             "fields": ["summary", "description", "status"]
# #         }
# #         response = requests.get(url, params=query, auth=(self.username, self.api_token))
# #         return response.json()

# if __name__ == "__main__":  
#     print("Server started")
#     mcp.run(transport="http")