import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.tools import Tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from datetime import datetime
import math

st.set_page_config(page_title="AI Research Assistant", page_icon="🔍", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
    }
    .tool-call {
        background-color: #f0f2f6;
        padding: 0.5rem;
        border-radius: 0.25rem;
        margin: 0.5rem 0;
        font-family: monospace;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

st.title("🔍 AI Research Assistant")
st.caption("An intelligent agent that can search the web, perform calculations, and retrieve information")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("OpenAI API Key", type="password", help="Get your key from platform.openai.com")
    
    st.divider()
    
    st.header("🛠️ Available Tools")
    st.markdown("""
    - 🌐 **Web Search**: Search the internet for current information
    - 🧮 **Calculator**: Perform mathematical calculations
    - 📚 **Wikipedia**: Look up encyclopedic information
    - 🕐 **Current Time**: Get current date and time
    """)
    
    st.divider()
    
    st.header("💡 Example Queries")
    st.markdown("""
    - "What's the current price of Bitcoin?"
    - "Calculate the compound interest on $10,000 at 5% for 10 years"
    - "Who won the Nobel Prize in Physics last year?"
    - "What's the weather forecast for New York?"
    - "Compare the GDP of USA and China"
    """)

# Define custom tools
def calculator_func(expression: str) -> str:
    """Evaluates mathematical expressions. Use Python math syntax."""
    try:
        # Safe evaluation of math expressions
        allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
        allowed_names["abs"] = abs
        allowed_names["round"] = round
        
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return f"Result: {result}"
    except Exception as e:
        return f"Error calculating: {str(e)}"

def current_time_func(dummy: str = "") -> str:
    """Returns the current date and time."""
    now = datetime.now()
    return f"Current date and time: {now.strftime('%Y-%m-%d %H:%M:%S %Z')}"

# Initialize tools
def get_tools():
    search = DuckDuckGoSearchRun()
    wikipedia = WikipediaAPIWrapper()
    
    tools = [
        Tool(
            name="WebSearch",
            func=search.run,
            description="Useful for searching the internet for current information, news, facts, or any recent data. Input should be a search query string."
        ),
        Tool(
            name="Calculator",
            func=calculator_func,
            description="Useful for performing mathematical calculations. Input should be a mathematical expression like '2 + 2' or 'sqrt(16) * 5'. Supports basic operations (+, -, *, /), exponents (**), and math functions (sqrt, sin, cos, log, etc)."
        ),
        Tool(
            name="Wikipedia",
            func=wikipedia.run,
            description="Useful for looking up factual, encyclopedic information about people, places, concepts, historical events, etc. Input should be a search query."
        ),
        Tool(
            name="CurrentTime",
            func=current_time_func,
            description="Returns the current date and time. No input needed, just call it."
        )
    ]
    
    return tools

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'agent_executor' not in st.session_state:
    st.session_state.agent_executor = None

# Initialize agent if API key is provided
if api_key:
    if st.session_state.agent_executor is None:
        try:
            # Create LLM
            llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                temperature=0,
                openai_api_key=api_key
            )
            
            # Create prompt
            prompt = ChatPromptTemplate.from_messages([
                ("system", """You are a helpful research assistant with access to multiple tools.
                
Your job is to help users find information, perform calculations, and answer questions by using the available tools.

When using tools:
1. Think step-by-step about what information you need
2. Use the most appropriate tool for each task
3. Combine information from multiple tools when needed
4. Provide clear, well-formatted answers

Always explain your reasoning and cite which tools you used to find the information."""),
                MessagesPlaceholder(variable_name="chat_history", optional=True),
                ("human", "{input}"),
                MessagesPlaceholder(variable_name="agent_scratchpad")
            ])
            
            # Create agent
            tools = get_tools()
            agent = create_openai_tools_agent(llm, tools, prompt)
            
            # Create executor
            st.session_state.agent_executor = AgentExecutor(
                agent=agent,
                tools=tools,
                verbose=True,
                handle_parsing_errors=True,
                max_iterations=5
            )
            
            st.sidebar.success("✅ Agent initialized!")
            
        except Exception as e:
            st.sidebar.error(f"Error initializing agent: {str(e)}")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
        # Display tool calls if any
        if "tool_calls" in message and message["tool_calls"]:
            with st.expander("🔧 Tool Usage", expanded=False):
                for tool_call in message["tool_calls"]:
                    st.markdown(f"""
                    <div class="tool-call">
                    <strong>🛠️ {tool_call['tool']}</strong><br>
                    📥 Input: {tool_call['input']}<br>
                    📤 Output: {tool_call['output']}
                    </div>
                    """, unsafe_allow_html=True)

# Chat input
if prompt := st.chat_input("Ask me anything..."):
    if not api_key:
        st.error("⚠️ Please enter your OpenAI API key in the sidebar")
        st.stop()
    
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("🤔 Thinking and using tools..."):
            try:
                # Build chat history
                chat_history = []
                for msg in st.session_state.messages[:-1]:
                    if msg["role"] == "user":
                        chat_history.append(("human", msg["content"]))
                    else:
                        chat_history.append(("assistant", msg["content"]))
                
                # Get response from agent
                response = st.session_state.agent_executor.invoke({
                    "input": prompt,
                    "chat_history": chat_history
                })
                
                # Extract tool calls from intermediate steps
                tool_calls = []
                if "intermediate_steps" in response:
                    for action, output in response["intermediate_steps"]:
                        tool_calls.append({
                            "tool": action.tool,
                            "input": action.tool_input,
                            "output": output
                        })
                
                # Display response
                answer = response["output"]
                st.markdown(answer)
                
                # Display tool usage
                if tool_calls:
                    with st.expander("🔧 Tool Usage", expanded=False):
                        for tool_call in tool_calls:
                            st.markdown(f"""
                            <div class="tool-call">
                            <strong>🛠️ {tool_call['tool']}</strong><br>
                            📥 Input: {tool_call['input']}<br>
                            📤 Output: {tool_call['output']}
                            </div>
                            """, unsafe_allow_html=True)
                
                # Add assistant message
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "tool_calls": tool_calls
                })
                
            except Exception as e:
                error_msg = f"❌ Error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg,
                    "tool_calls": []
                })

else:
    if not api_key:
        st.info("👈 Enter your OpenAI API key in the sidebar to get started!")
    else:
        st.info("💬 Type a question or request in the chat box below")

# Footer
st.divider()
st.caption("Built with LangChain, OpenAI, and Streamlit | Demonstrates agentic AI with tool use")