**Component	             Responsibility**
Python	            Runs your application
Pydantic	        Defines and validates response structure
LangChain	        Connects and manages the agent workflow
create_agent()	    Creates the agent
Ollama	            Runs the model locally
Qwen2.5	            Understands instructions and generates responses
Tavily	            Searches the internet
Middleware	        Modifies model-call requests
agent.invoke()	    Executes the agent
AgentResponse	    Defines the expected final response format
