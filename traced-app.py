from langchain_openai import ChatOpenAI

# Initialize the model (automatically reads OPENAI_API_KEY from environment)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# 3 distinct prompts designed to vary in input/output token usage
prompts = [
    # Prompt 1: Short input, very short output (Low cost, low latency)
    "What is the capital of Tamil Nadu? Reply in one word.",
    
    # Prompt 2: Medium input, structured medium output (Moderate cost & latency)
    "Explain the difference between a list and a tuple in Python in 3 bullet points.",
    
    # Prompt 3: Longer context/instruction, long generative output (High cost & latency)
    (
        "You are a senior software architect. Design a high-level architecture for a "
        "real-time food delivery tracking system. Include components for the mobile app, "
        "API gateway, location streaming service, database choices, and caching strategy. "
        "Provide a detailed explanation for each layer."
    )
]

for index, prompt in enumerate(prompts, start=1):
    print(f"--- Prompt {index} ---")
    response = llm.invoke(prompt)
    print(response.content)
    print("\n")