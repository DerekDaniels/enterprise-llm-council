#!/usr/bin/env python3

from crewai import Crew, Process
from agents.council_agents import create_council
from tasks.council_tasks import create_tasks
from dotenv import load_dotenv
import sys
import os
from datetime import datetime

load_dotenv()

def run_council(topic: str):
    print(f"\n{'='*60}")
    print(f"🧠 LLM COUNCIL SESSION")
    print(f"Topic: {topic}")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")

    # Create agents
    analyst, critic, synthesizer = create_council(topic)

    # Create tasks
    tasks = create_tasks(analyst, critic, synthesizer, topic)

    # Assemble the council
    council = Crew(
        agents=[analyst, critic, synthesizer],
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )

    # Run the council session
    result = council.kickoff()

    # Save output
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/council_brief_{timestamp}.md"

    with open(filename, "w") as f:
        f.write(f"# Council Brief: {topic}\n")
        f.write(f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n")
        f.write(str(result))

    print(f"\n{'='*60}")
    print(f"✅ Council session complete.")
    print(f"📄 Brief saved to: {filename}")
    print(f"{'='*60}\n")

    return result

if __name__ == "__main__":
    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:])
    else:
        topic = input("Enter the topic for your council session: ")

    run_council(topic)

