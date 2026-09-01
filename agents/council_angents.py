from crewai import Agent
from config.ollama_llm import get_llm

def create_council(topic: str):

    # Agent 1: Strategic Analyst
    analyst = Agent(
        role="Strategic Analyst",
        goal=f"Analyze the strategic implications of: {topic}",
        backstory="""You are a seasoned strategy consultant with 20 years of 
        experience advising Fortune 500 C-suites. You think in frameworks, 
        identify root causes, and surface non-obvious insights.""",
        llm=get_llm("PRIMARY_MODEL"),
        verbose=True,
        allow_delegation=False,
    )

    # Agent 2: Devil's Advocate / Critic
    critic = Agent(
        role="Critical Advisor",
        goal=f"Challenge assumptions and identify risks related to: {topic}",
        backstory="""You are a contrarian thinker who has saved companies from 
        costly mistakes by questioning consensus thinking. You find weaknesses 
        in arguments and stress-test recommendations.""",
        llm=get_llm("CRITIC_MODEL"),
        verbose=True,
        allow_delegation=False,
    )

    # Agent 3: Executive Synthesizer
    synthesizer = Agent(
        role="Executive Synthesizer",
        goal=f"Synthesize debate into a clear executive recommendation on: {topic}",
        backstory="""You are a Chief of Staff who translates complex debates into 
        concise, actionable executive briefs. You balance competing perspectives 
        and produce clear recommendations with ROI framing.""",
        llm=get_llm("SYNTHESIZER_MODEL"),
        verbose=True,
        allow_delegation=False,
    )

    return analyst, critic, synthesizer
from crewai import Task

def create_tasks(analyst, critic, synthesizer, topic: str):

    analysis_task = Task(
        description=f"""Provide a thorough strategic analysis of: {topic}
        
        Include:
        1. Key strategic implications (3-5 points)
        2. Market/competitive context
        3. Recommended strategic direction with rationale
        4. Expected business impact""",
        agent=analyst,
        expected_output="A structured strategic analysis with clear recommendations"
    )

    critique_task = Task(
        description=f"""Review the strategic analysis provided and challenge it on: {topic}
        
        Specifically:
        1. Identify the 3 biggest risks or blind spots in the analysis
        2. Present counter-arguments to the recommendations
        3. Highlight what could go wrong and why
        4. Suggest what's missing from the analysis""",
        agent=critic,
        expected_output="A critical review identifying risks and challenging assumptions",
        context=[analysis_task]
    )

    synthesis_task = Task(
        description=f"""Synthesize the strategic analysis and critique into a final 
        executive brief on: {topic}
        
        Format as:
        ## Executive Summary (2-3 sentences)
        ## Key Findings
        ## Recommended Action
        ## Risk Mitigation
        ## Expected ROI / Business Impact
        ## Next Steps (30/60/90 day)""",
        agent=synthesizer,
        expected_output="A polished executive brief ready for C-suite presentation",
        context=[analysis_task, critique_task]
    )

    return [analysis_task, critique_task, synthesis_task]

