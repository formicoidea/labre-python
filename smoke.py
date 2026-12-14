import os
from labre_client import LabreClient

client = LabreClient(base_url=os.environ["LABRE_BASE_URL"], token=os.environ["LABRE_TOKEN"])
client.list_workspaces()
print("GET /v1/workspaces OK")
