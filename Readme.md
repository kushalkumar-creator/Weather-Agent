# AI Command & Weather Agent

An AI-powered command execution and weather assistant built using Python, Groq API, and the OpenAI Python SDK. The agent understands natural language queries, plans actions, selects appropriate tools, executes them, observes the results, and generates a final response.

## Overview

This project demonstrates the fundamentals of **AI Agents and Tool Calling** through a simple agentic workflow.

Unlike a traditional chatbot that only generates text, this agent can interact with external services and execute system commands using predefined Python functions.

The agent follows a structured workflow:

**Start → Plan → Action → Observe → Output**

## Features

- **Natural Language Understanding:** Understands user instructions in natural language.
- **Weather Information:** Retrieves current weather information for a specified city using wttr.in.
- **Command Execution:** Executes Windows CMD commands through Python's `os.system()`.
- **Tool Selection:** Automatically selects the appropriate tool based on the user's query.
- **Agentic Workflow:** Uses a structured planning and execution loop.
- **JSON Responses:** Uses JSON mode to maintain structured communication with the Groq API.
- **Conversation Context:** Maintains conversation history during the session.

## Tech Stack

| Technology        | Purpose                         |
| ----------------- | ------------------------------- |
| Python            | Core programming language       |
| Groq API          | LLM inference                   |
| GPT-OSS 120B      | Language model                  |
| OpenAI Python SDK | API communication               |
| Requests          | Weather API requests            |
| python-dotenv     | Environment variable management |
| wttr.in           | Weather information             |

## Project Architecture

```text
User Query
    |
    v
  AI Agent
    |
    v
   PLAN
    |
    v
  ACTION
    |
    v
 Tool Selection
    |
    +-------------------+
    |                   |
    v                   v
get_weather         run_command
    |                   |
    v                   v
Weather API        Windows CMD
    |                   |
    +---------+---------+
              |
              v
           OBSERVE
              |
              v
            OUTPUT
              |
              v
        Final Response
```

## Agent Workflow

The agent operates through five stages:

### 1. Start

Receives the user's query and begins processing it.

### 2. Plan

The LLM analyses the query and determines what needs to be done.

Example:

```json
{
  "step": "plan",
  "content": "The user wants to know the current weather in Bengaluru."
}
```

### 3. Action

The agent selects an appropriate tool and provides the required input.

Example:

```json
{
  "step": "action",
  "function": "get_weather",
  "input": "Bengaluru"
}
```

### 4. Observe

The selected Python function executes and returns its result. The observation is added to the conversation history.

### 5. Output

The LLM processes the observation and generates a final response for the user.

## Available Tools

### 1. get_weather(city)

- Accepts a city name.
- Sends a request to wttr.in.
- Retrieves current weather conditions and temperature.
- Returns the weather information.

### 2. run_command(command)

- Accepts a Windows CMD command.
- Executes the command using Python's `os.system()`.
- Returns the command's exit status.

**Note:** This tool currently executes system commands directly. Unrestricted command execution can be dangerous. Use appropriate command restrictions before deploying this project.

## Installation and Setup

### Prerequisites

- Python 3.10+
- Groq API Key
- Basic understanding of Python

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd <your-project-folder>
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install openai requests python-dotenv
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project directory:

```env
GROQ_API_KEY2=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/keys).

### Step 5: Run the Project

```bash
python main.py
```

## Usage Examples

**Example 1: Weather Information**

```text
> What is the weather in Bengaluru?

🧠: The user wants current weather information.
🧠: I should use the get_weather tool.
🛠️: Tool Called: get_weather of Bengaluru
🤖: The weather in Bengaluru is Partly cloudy +28°C.
```

**Example 2: Create a File**

```text
> Create a file named magic.txt in the current directory.

🧠: The user wants to create a file.
🧠: I should use the run_command tool.
🛠️: Tool Called: run_command
🤖: The file has been created successfully.
```

**Example 3: Exit the Agent**

```text
> bye
```

## Learning Outcomes

Through this project, the following concepts are explored:

- Understanding AI Agents.
- Understanding the difference between chatbots and AI agents.
- LLM-based planning and decision-making.
- Tool calling using Python functions.
- Structured JSON responses.
- Maintaining conversation history.
- Implementing an agentic execution loop.
- Integrating external APIs with LLMs.

## Future Improvements

- Implement proper native function/tool calling.
- Add more tools for file management and system operations.
- Implement command validation and execution restrictions.
- Add error handling and retry mechanisms.
- Support multiple operating systems.
- Introduce memory and persistent conversation history.
- Add a graphical user interface.

## Author

**Kushal Kumar**

Computer Science Engineering Student | AI & Software Development Enthusiast

---

_Built as a hands-on project to understand the fundamentals of AI Agents, LLMs, and tool execution._
