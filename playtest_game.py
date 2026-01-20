import asyncio
import os
from llama_index.llms.openai_like import OpenAILike
from droidrun import DroidAgent

async def run_game_test():
    # 1. SET YOUR KEYS MANUALLY (To avoid 'export' errors)
    os.environ["OPENROUTER_API_KEY"] = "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"
    os.environ["MOBILERUN_API_KEY"] = "dr_sk_npEiybkzpVCcQwXhtkyXzmzFxbJugclrEYvZXZzdZBqPrNQQEQpHNtcvpOyIIyvO"

    # 2. CONFIGURE THE OPENROUTER BRAIN (Free Model)
    llm = OpenAILike(
        model="google/gemini-2.0-flash-exp:free",
        api_base="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
        is_chat_model=True
    )

    # 3. DEFINE THE PLAYTEST MISSION
    # This is where your B2B "Game Studio" value comes in!
    mission = """
    1. Find and launch the 'Subway Surfers' app.
    2. Start a new game run.
    3. Use vision to avoid obstacles (trains, barriers).
    4. If you crash, record the reason why and restart the level.
    """

    # 4. INITIALIZE THE CLOUD AGENT
    agent = DroidAgent(
        goal=mission,
        llm=llm,
        vision=True,         # REQUIRED for games
        reasoning=True,      # Let the agent plan its moves
        device_type="cloud"  # This uses your Mobilerun credits
    )

    print("🚀 Connecting to Mobilerun Cloud and starting Playtest...")
    result = await agent.run()
    print(f"Test Summary: {result.summary}")

if __name__ == "__main__":
    asyncio.run(run_game_test())