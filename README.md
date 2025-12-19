# 🔗 LogicLoom — Visual Pipeline DAG Validator

**LogicLoom-Visual-Pipeline-DAG-Validator** is a full-stack web application for **building, visualizing, and validating node-based workflows**.  
It allows users to create pipelines using a **drag-and-drop interface** and verifies whether the pipeline forms a **Directed Acyclic Graph (DAG)** using a robust graph algorithm.

> 🚀 Ideal for AI pipelines, workflow orchestration, and graph-based systems.

---

## 🌟 Key Features

### 🧩 Interactive Node-Based Canvas
- Drag, drop, and connect nodes visually
- Built using **React Flow**
- Supports custom node types (Input, LLM, Output, etc.)

### ⚡ Real-Time DAG Validation
- Instantly detects **circular dependencies**
- Displays validation results live
- Prevents infinite execution loops

### 🧠 Graph Algorithm Powered
- Implements **Kahn’s Algorithm**
- Ensures mathematically correct DAG validation

### 🚀 Performance Optimised
- Debounced state updates
- Reduced backend API calls
- Smooth performance for complex pipelines

### 🛠️ Modern Full-Stack Architecture
- **FastAPI** backend for speed and scalability
- **React** frontend for flexibility and UI control

---

## 🧠 Core Logic: Detecting Cycles in Pipelines

A valid pipeline must be a **Directed Acyclic Graph (DAG)**.  
LogicLoom analyses the workflow graph to ensure **no node depends on itself directly or indirectly**.

---

### ✅ Valid DAG (Success Case)
- Clear start and end nodes
- No circular dependencies

![Valid DAG](assets/valid-dag.png)

---

### ❌ Cyclic Graph (Failure Case)
- Nodes form a loop (e.g., A → B → A)
- Would cause infinite execution

![Cyclic DAG](assets/cyclic-dag.png)

---

## 🛠️ Tech Stack

### Frontend
- **React.js**
- **React Flow**
- **Zustand** (State Management)

### Backend
- **Python**
- **FastAPI**
- **Pydantic**

### Communication
- **REST API (JSON)**
- **CORS Enabled**

---

## 🚀 Getting Started

### ✅ Prerequisites
- **Node.js** v16+
- **Python** 3.8+

---

## 📦 Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/LogicLoom-Visual-Pipeline-DAG-Validator.git
cd LogicLoom-Visual-Pipeline-DAG-Validator
