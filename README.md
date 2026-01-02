# 🔍 AI Research Assistant - Intelligent Agent with Multi-Tool Capabilities

An advanced AI agent powered by LangChain and OpenAI that can autonomously use multiple tools to research information, perform calculations, and answer complex queries. Demonstrates modern agentic AI workflows and function calling.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-Agents-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-Function_Calling-orange.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-latest-red.svg)

## 🎯 Features

- **🤖 Autonomous Agent**: Self-directed AI that chooses appropriate tools for each task
- **🌐 Web Search**: Real-time internet search for current information and news
- **🧮 Calculator**: Mathematical computations using Python math expressions
- **📚 Wikipedia Integration**: Access to encyclopedic knowledge base
- **🕐 Time Awareness**: Current date and time information
- **💬 Conversational Memory**: Maintains context across multi-turn conversations
- **🔍 Tool Transparency**: Shows which tools were used and their outputs
- **⚡ Multi-Step Reasoning**: Chains multiple tools to solve complex queries

## 🚀 Live Demo

[Deploy link will go here]

## 🛠️ Tech Stack

- **LLM**: OpenAI GPT-3.5-turbo with function calling
- **Agent Framework**: LangChain Agents with OpenAI Tools
- **Search**: DuckDuckGo Search API
- **Knowledge Base**: Wikipedia API
- **Frontend**: Streamlit
- **Tools**: Custom Python tools for calculations and time

## 📋 How It Works

### Architecture

```
User Query → Agent (LLM) → Tool Selection → Tool Execution → Response Synthesis
                ↑                                              ↓
                └──────────── Feedback Loop ──────────────────┘
```

### Agent Decision Flow

1. **Query Analysis**: Agent analyzes the user's question
2. **Tool Selection**: Determines which tool(s) are needed
3. **Tool Execution**: Executes selected tools with appropriate inputs
4. **Result Processing**: Processes tool outputs
5. **Response Generation**: Synthesizes information into coherent answer
6. **Iteration**: May use multiple tools in sequence if needed

### Example: Multi-Tool Query

**User asks**: *"What's the current Bitcoin price and what's 5% of that value?"*

**Agent workflow:**
1. Uses **WebSearch** → Finds current Bitcoin price ($45,000)
2. Uses **Calculator** → Calculates 5% of $45,000 = $2,250
3. Synthesizes answer with both pieces of information

## 🏃 Quick Start

### Prerequisites

- Python 3.10 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation

```bash
# Clone the repository
git clone https://github.com/murtazaai/ai-research-agent.git
cd ai-research-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running Locally

```bash
streamlit run app.py
```

The application will open at `http://localhost:8501`

### Usage

1. Enter your OpenAI API key in the sidebar
2. Type your question in the chat box
3. Watch as the agent selects and uses tools
4. View tool usage details in the expandable section

## 💡 Example Queries

### Information Retrieval
- "What are the latest developments in quantum computing?"
- "Who won the Nobel Prize in Literature last year?"
- "What's the weather forecast for Tokyo?"

### Calculations
- "Calculate the compound interest on $50,000 at 6% annual rate for 15 years"
- "What's the square root of 256 times 12?"
- "Calculate the area of a circle with radius 7.5"

### Multi-Tool Queries
- "Search for Tesla's stock price and calculate what 100 shares would cost"
- "Find the population of India and calculate how many times it fits into the world population"
- "What's the current time in UTC and how many hours until midnight?"

### Research Tasks
- "Compare the GDP of USA, China, and Germany"
- "Explain quantum entanglement and give me the latest research on it"
- "Who invented the telephone and when was the patent filed?"

## 🏗️ Project Structure

```
ai-research-agent/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── .gitignore             # Git ignore file
└── .env.example           # Example environment variables
```

## 🔧 Available Tools

### 1. Web Search 🌐
- **Purpose**: Search the internet for current information
- **Use Cases**: News, current events, prices, weather, recent data
- **Backend**: DuckDuckGo Search API

### 2. Calculator 🧮
- **Purpose**: Perform mathematical calculations
- **Supported Operations**: 
  - Basic: +, -, *, /, **
  - Functions: sqrt, sin, cos, tan, log, exp
  - Constants: pi, e
- **Example**: `sqrt(144) * 5 + 10`

### 3. Wikipedia 📚
- **Purpose**: Retrieve encyclopedic information
- **Use Cases**: Biographies, historical events, scientific concepts
- **Backend**: Wikipedia API

### 4. Current Time 🕐
- **Purpose**: Get current date and time
- **Format**: YYYY-MM-DD HH:MM:SS

## ⚙️ Configuration

### Customizing the Agent

Edit these parameters in `app.py`:

```python
# Model configuration
llm = ChatOpenAI(
    model="gpt-3.5-turbo",  # or "gpt-4" for better reasoning
    temperature=0,           # 0 = deterministic, 1 = creative
    openai_api_key=api_key
)

# Agent configuration
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,           # Show detailed logs
    max_iterations=5,       # Max tool calls per query
    handle_parsing_errors=True
)
```

### Adding Custom Tools

Create new tools using the LangChain Tool class:

```python
from langchain.tools import Tool

custom_tool = Tool(
    name="CustomTool",
    func=your_function,
    description="Clear description of when to use this tool"
)
```

## 🎓 Technical Highlights

### Function Calling
Uses OpenAI's function calling feature to dynamically select and execute tools based on natural language input.

### Agent Architecture
Implements LangChain's `create_openai_tools_agent` for sophisticated tool orchestration.

### Error Handling
- Graceful handling of tool failures
- Parsing error recovery
- API rate limit management

### Conversation Memory
Maintains chat history using `MessagesPlaceholder` for context-aware responses.

## 🔒 Security & Privacy

- API keys stored only in session state (not persisted)
- Calculator uses safe `eval` with restricted namespace
- No user data logged or stored
- All tool calls happen server-side

## 🚀 Deployment

### Streamlit Cloud (Free)

1. Push to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Deploy from repository
4. Users provide their own API keys

### Docker Deployment

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501"]
```

## 📊 Performance

- **Query Response Time**: 2-8 seconds (depends on tool usage)
- **Tool Execution**: Parallel where possible
- **Cost**: ~$0.002-0.01 per query (varies with tool usage)
- **Max Iterations**: 5 tool calls per query (configurable)

## 🛣️ Roadmap

- [ ] Add more tools (email, calendar, database queries)
- [ ] Implement tool result caching
- [ ] Add voice input/output
- [ ] Custom tool creation UI
- [ ] Multi-agent collaboration
- [ ] Export conversation history
- [ ] Local LLM support (Ollama integration)
- [ ] Memory persistence across sessions

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional tool integrations
- Enhanced error handling
- UI/UX improvements
- Performance optimizations

## 📝 License

MIT License - see LICENSE file for details

## 👤 Author

**Murtaza Ali Imtiaz**
- LinkedIn: [LinkedIn](https://linkedin.com/in/murtazai)
- GitHub: [@murtazaai](https://github.com/murtazaai)
- Portfolio: [murtazai.com](https://murtazai.com)

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/) Agents framework
- Powered by [OpenAI](https://openai.com/) function calling
- Search by [DuckDuckGo](https://duckduckgo.com/)
- Knowledge from [Wikipedia](https://wikipedia.org/)
- UI by [Streamlit](https://streamlit.io/)

## 📚 Learn More

- [LangChain Agents Documentation](https://python.langchain.com/docs/modules/agents/)
- [OpenAI Function Calling Guide](https://platform.openai.com/docs/guides/function-calling)
- [Building Agentic Systems](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/)

---

⭐ **If you find this project useful, please star it!**

**Questions?** Open an issue or reach out on LinkedIn.

## 🏷️ Keywords

AI Agent | LangChain | Function Calling | Tool Use | OpenAI | Autonomous AI | Multi-Agent Systems | Agentic AI | RAG | LLM Applications
