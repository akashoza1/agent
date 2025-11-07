"""
Mini AI Agent - Demo Script

This script demonstrates the agent's capabilities with various tasks.
Run this to see the agent in action!
"""

import time
from agent import MiniAgent


def print_header(text: str):
    """Print a nice header for each demo."""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")


def demo_1_simple_calculation():
    """Demo 1: Simple calculation using calculator tool."""
    print_header("DEMO 1: Simple Math Problem")
    agent = MiniAgent(api_provider="openai")
    agent.run("What is 157 multiplied by 89? Please calculate it.")
    time.sleep(1)


def demo_2_information_search():
    """Demo 2: Searching for information."""
    print_header("DEMO 2: Information Search")
    agent = MiniAgent(api_provider="openai")
    agent.run("Search for information about AI agents and tell me what you find.")
    time.sleep(1)


def demo_3_file_operations():
    """Demo 3: Writing and reading files."""
    print_header("DEMO 3: File Operations")
    agent = MiniAgent(api_provider="openai")
    agent.run(
        "Create a file called 'demo_output.txt' with a short poem about AI. "
        "Then read it back to me."
    )
    time.sleep(1)


def demo_4_complex_task():
    """Demo 4: Complex task requiring multiple tools."""
    print_header("DEMO 4: Complex Multi-Tool Task")
    agent = MiniAgent(api_provider="openai")
    agent.run(
        "I need a weather report for New York, and then calculate "
        "what the temperature would be if it increased by 15%. "
        "Finally, save the result to a file called 'weather_report.txt'."
    )
    time.sleep(1)


def demo_5_current_time():
    """Demo 5: Getting current time."""
    print_header("DEMO 5: Time and Date")
    agent = MiniAgent(api_provider="openai")
    agent.run("What time is it right now?")
    time.sleep(1)


def run_all_demos():
    """Run all demos in sequence."""
    print("\n" + "🤖 "*20)
    print("        MINI AI AGENT - FULL DEMONSTRATION")
    print("🤖 "*20 + "\n")

    print("This demo will show the agent:")
    print("  ✓ Performing calculations")
    print("  ✓ Searching for information")
    print("  ✓ Working with files")
    print("  ✓ Handling complex multi-step tasks")
    print("  ✓ Using multiple tools together")
    print("\nStarting in 3 seconds...\n")
    time.sleep(3)

    try:
        # Run all demos
        demo_1_simple_calculation()
        demo_2_information_search()
        demo_3_file_operations()
        demo_4_complex_task()
        demo_5_current_time()

        # Final summary
        print_header("DEMO COMPLETE! 🎉")
        print("The agent successfully:")
        print("  ✓ Used the calculator tool")
        print("  ✓ Searched for information")
        print("  ✓ Created and read files")
        print("  ✓ Handled complex multi-step tasks")
        print("  ✓ Made autonomous decisions about which tools to use")
        print("\nCheck your directory for the files created:")
        print("  - demo_output.txt")
        print("  - weather_report.txt")
        print("\nYou can now modify agent.py to add more tools or change behavior!")
        print("=" * 70)

    except Exception as e:
        print("\n" + "="*70)
        print(f"❌ Error occurred: {e}")
        print("="*70)
        print("\nTroubleshooting:")
        print("1. Make sure you have a .env file with your API key")
        print("2. Check that you installed requirements: pip install -r requirements.txt")
        print("3. Verify your API key is correct and has credits")
        print("\nFor help, see README.md")


def interactive_mode():
    """Run the agent in interactive mode."""
    print_header("INTERACTIVE MODE")
    print("Type your requests and watch the agent work!")
    print("Type 'quit' to exit.\n")

    agent = MiniAgent(api_provider="openai")

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\nGoodbye! 👋")
                break

            if not user_input:
                continue

            agent.run(user_input)

        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    import sys

    # Check command line arguments
    if len(sys.argv) > 1 and sys.argv[1] == "interactive":
        # Run in interactive mode
        interactive_mode()
    else:
        # Run the full demo
        run_all_demos()

        # Offer interactive mode
        print("\n" + "-"*70)
        response = input("\nWant to try interactive mode? (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            interactive_mode()
