from app.llm.chain import UIGenerationChain
import asyncio

async def test_chain():
    # Test data
    loan_data = {
        "min_amount": 5000,
        "max_amount": 75000,
        "default_amount": 20000,
        "step_amount": 1000,
        "tenures": [12, 24, 36, 48, 60],
        "default_tenure": 36,
        "interest_rate": 8.5
    }

    # Initialize chain
    chain = UIGenerationChain()

    # Test different prompts
    prompts = [
        "Show me a loan selection screen",
        "Create a UI for selecting loan amount with EMI display",
        "Generate a simple loan application interface"
    ]

    for prompt in prompts:
        print(f"\nTesting prompt: {prompt}")
        try:
            result = await chain.generate_ui(prompt, loan_data)
            print("Generated UI:")
            print(result)
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    asyncio.run(test_chain())