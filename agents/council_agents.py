from crewai import Agent

def create_council(topic: str):

    analyst = Agent(
        role="Strategic Analyst",
        goal=f"Analyze the strategic implications of: {topic}",
        backstory="""You are a seasoned strategy consultant with 20 years of 
        experience advising Fortune 500 C-suites. You think in frameworks, 
        identify root causes, and surface non-obvious insights.""",
        llm="ollama/llama3:8b",
        verbose=True,
        allow_delegation=False,
    )

    critic = Agent(
        role="Critical Advisor",
        goal=f"Challenge assumptions and identify risks related to: {topic}",
        backstory="""You are a contrarian thinker who has saved companies from 
        costly mistakes by questioning consensus thinking.""",
        llm="ollama/mistral:7b",
        verbose=True,
        allow_delegation=False,
    )

    synthesizer = Agent(
        role="Executive Synthesizer",
        goal=f"Synthesize debate into a clear executive recommendation on: {topic}",
        backstory="""You are a Chief of Staff who translates complex debates into 
        concise, actionable executive briefs.""",
        llm="ollama/gemma2:9b",
        verbose=True,
        allow_delegation=False,
    )

    return analyst, critic, synthesizer
