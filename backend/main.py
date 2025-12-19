# /backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Enable CORS so your React app can talk to the server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models for the Pipeline Parser
class Node(BaseModel):
    id: str

class Edge(BaseModel):
    source: str
    target: str

class PipelineRequest(BaseModel):
    nodes: List[Node]
    edges: List[Edge]

# Model for the Node Update (to fix the 404 error)
class NodeUpdate(BaseModel):
    nodeId: str
    field: str
    value: str

def check_is_dag(nodes, edges):
    node_ids = [n.id for n in nodes]
    adj = {node_id: [] for node_id in node_ids}
    in_degree = {node_id: 0 for node_id in node_ids}

    for edge in edges:
        if edge.source in adj and edge.target in in_degree:
            adj[edge.source].append(edge.target)
            in_degree[edge.target] += 1

    queue = [n for n in node_ids if in_degree[n] == 0]
    count = 0

    while queue:
        u = queue.pop(0)
        count += 1
        for v in adj[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)

    return count == len(node_ids)

# --- Endpoints ---

@app.post("/pipelines/parse")
async def parse_pipeline(pipeline: PipelineRequest):
    is_dag = check_is_dag(pipeline.nodes, pipeline.edges)
    return {
        "num_nodes": len(pipeline.nodes),
        "num_edges": len(pipeline.edges),
        "is_dag": is_dag
    }

@app.post("/update_node")
async def update_node(update: NodeUpdate):
    # This endpoint now exists, so the 404 error will disappear
    print(f"Node {update.nodeId} updated: {update.field} = {update.value}")
    return {"status": "success"}