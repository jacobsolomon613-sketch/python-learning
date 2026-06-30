import asyncio
import time

# Simulated async LLM call
async def call_llm():
    print("Calling LLM...")
    await asyncio.sleep(2)   # simulate API delay
    return "LLM Response received!"

# Another async task
async def say_hello():
    await asyncio.sleep(2)
    print("Hello World!")

# Main async function
async def main():
    start = time.time()

    # ✅ Correct: using await / gather
    results = await asyncio.gather(
        call_llm(),
        say_hello()
    )

    print(results[0])  # LLM result

    total = time.time() - start
    print(f"Total time: {total:.2f} seconds")

# ✅ Run the async program
if __name__ == "__main__":
    asyncio.run(main())