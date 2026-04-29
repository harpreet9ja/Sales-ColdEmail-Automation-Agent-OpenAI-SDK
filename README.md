# 📧 AI Sales Manager Agent (Cold Email Automation)

This project demonstrates an **AI-powered multi-agent system** that generates and sends the **best cold sales email** using multiple agent personas.

Built using:

- OpenAI Agents SDK
- Async execution
- SendGrid for email delivery

---

## 🚀 Overview

The system simulates a **Sales Manager** who:

1. Uses **3 different AI sales agents** to generate cold email drafts:
   - Professional
   - Humorous
   - Concise (Busy)

2. Evaluates all drafts

3. Selects the **best one**

4. Sends it via **SendGrid**

---

## 🧠 Agent Architecture

### 🔹 Sales Agents

- **Professional Agent** → Formal, serious tone
- **Humorous Agent** → Engaging, witty tone
- **Busy Agent** → Short, direct emails

Each agent is converted into a **tool** using:

```python
agent.as_tool(...)
```

---

### 🔹 Sales Manager Agent

The manager:

- Calls all 3 agents as tools
- Compares outputs
- Selects the best email
- Uses `send_email` tool to deliver

---

## 🛠️ Tools Used

### 1. Sales Agent Tools

- `sales_agent1`
- `sales_agent2`
- `sales_agent3`

👉 Generate email drafts

---

### 2. Email Tool

```python
@function_tool
def send_email(email_content: str)
```

👉 Sends email using SendGrid

---

## ⚙️ Setup

### 1️⃣ Install dependencies

```bash
uv add openai-agents python-dotenv sendgrid
```

---

### 2️⃣ Create `.env` file

```env
OPENAI_API_KEY=your_openai_key
SENDGRID_API_KEY=your_sendgrid_key
FROM_EMAIL_KEY=verified_sender@example.com
TO_EMAIL_KEY=recipient@example.com
```

---

### 3️⃣ Run the app

```bash
uv run python main.py
```

---

## 🔄 Execution Flow

```text
User Input
   ↓
Sales Manager Agent
   ↓
Calls 3 Sales Agents (tools)
   ↓
Generates 3 drafts
   ↓
Selects best email
   ↓
Calls send_email tool
   ↓
Email sent via SendGrid
```

---

## 📦 Key Code Components

### 🔹 Agent Initialization

```python
sales_agent1 = Agent(...)
```

---

### 🔹 Tool Conversion

```python
tool1 = sales_agent1.as_tool(...)
```

---

### 🔹 Runner Execution

```python
response = await Runner.run(sales_manager, input=...)
```

---

## ⚠️ Notes

- Ensure **SendGrid sender email is verified**
- `.env` must be correctly loaded
- Only **one email is sent per execution** (by design)

---

---

## 🧠 Key Concept

This project showcases:

👉 **Multi-agent orchestration using tools**
👉 **LLM decision-making + execution loop**
👉 **Real-world automation (email delivery)**

---

## 📌 One-line Summary

> AI Sales Manager uses multiple agent personas to generate, evaluate, and send the best cold email automatically.

---

## 🙌 Credits

Built as part of experimentation with OpenAI Agents SDK and async Python workflows.
