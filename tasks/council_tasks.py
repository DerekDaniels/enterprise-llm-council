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
        4. Suggest what is missing from the analysis""",
        agent=critic,
        expected_output="A critical review identifying risks and challenging assumptions",
        context=[analysis_task]
    )

    synthesis_task = Task(
        description=f"""Synthesize the strategic analysis and critique into a final
        executive brief on: {topic}

        Format as:
        Executive Summary (2-3 sentences)
        Key Findings
        Recommended Action
        Risk Mitigation
        Expected ROI / Business Impact
        Next Steps (30/60/90 day)""",
        agent=synthesizer,
        expected_output="A polished executive brief ready for C-suite presentation",
        context=[analysis_task, critique_task]
    )

    return [analysis_task, critique_task, synthesis_task]
