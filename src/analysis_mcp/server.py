"""FastMCP server for critical thinking and multi-perspective analysis."""

from fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("analysis-mcp")


def _deconstruct_claim(claim: str) -> dict:
    """Break down a claim into its core assumptions, supporting evidence, and implications.
    
    Args:
        claim: The statement, argument, or assertion to deconstruct
        
    Returns:
        A structured analysis containing assumptions, evidence requirements, and implications
    """
    analysis_prompt = f"""Deconstruct the following claim into its components:

CLAIM: {claim}

Provide a structured analysis:

1. ASSUMPTIONS: List all implicit and explicit assumptions this claim relies on
2. EVIDENCE NEEDED: What evidence would be required to support or refute this claim?
3. IMPLICATIONS: What are the logical consequences if this claim is true? If false?
4. HIDDEN PREMISES: What unstated beliefs or values does this claim depend on?

Be rigorous, neutral, and comprehensive."""
    
    return {
        "claim": claim,
        "analysis": analysis_prompt,
        "note": "This is a prompt template. Connect to an LLM to generate actual analysis."
    }


def _compare_positions(topic: str, positions: list[str] = None) -> dict:
    """Compare different perspectives, ideologies, or interpretations of a topic.
    
    Args:
        topic: The event, issue, or situation to analyze
        positions: Optional list of specific perspectives to compare (e.g., ["liberal", "conservative", "libertarian"])
        
    Returns:
        A comparative analysis across multiple viewpoints
    """
    if positions is None:
        positions = ["progressive", "conservative", "libertarian", "socialist", "technocratic"]
    
    analysis_prompt = f"""Analyze the following topic from multiple perspectives:

TOPIC: {topic}

For each perspective ({', '.join(positions)}), provide:

1. INTERPRETATION: How does this perspective understand/frame this topic?
2. CORE VALUES: What underlying values drive this interpretation?
3. PROPOSED SOLUTIONS: What actions or policies would this perspective support?
4. CRITIQUES: What would this perspective criticize about other views?
5. BLIND SPOTS: What might this perspective overlook or minimize?

Then provide a SYNTHESIS that identifies:
- Areas of agreement across perspectives
- Irreconcilable differences and why they exist
- Novel insights from combining perspectives

Be fair, rigorous, and avoid strawman arguments."""
    
    return {
        "topic": topic,
        "perspectives": positions,
        "analysis": analysis_prompt,
        "note": "This is a prompt template. Connect to an LLM to generate actual analysis."
    }


def _apply_lens(event: str, lens: str) -> dict:
    """Analyze an event through a specific analytical lens.
    
    Args:
        event: The event, situation, or phenomenon to analyze
        lens: The analytical lens to apply (historical, economic, geopolitical, psychological, 
              technological, sociocultural, philosophical, systems, media)
        
    Returns:
        Analysis of the event through the specified lens
    """
    valid_lenses = [
        "historical", "economic", "geopolitical", "psychological", 
        "technological", "sociocultural", "philosophical", "systems", "media"
    ]
    
    if lens not in valid_lenses:
        return {
            "error": f"Invalid lens. Choose from: {', '.join(valid_lenses)}"
        }
    
    lens_prompts = {
        "historical": "Compare to historical precedents and patterns. What similar events occurred? What were the outcomes? What lessons apply?",
        "economic": "Analyze resource flows, incentive structures, and class dynamics. Who benefits financially? What are the economic drivers?",
        "geopolitical": "Examine power balances, national interests, and strategic positioning. What are the realpolitik considerations?",
        "psychological": "Identify cognitive biases, emotional appeals, and propaganda techniques. How is perception being shaped?",
        "technological": "Explore how technology enables, constrains, or transforms the situation. What role do tools and systems play?",
        "sociocultural": "Analyze identity, norms, values, and group narratives. What cultural meaning is being constructed?",
        "philosophical": "Apply ethical frameworks and examine existential stakes. What moral principles are at play?",
        "systems": "Map feedback loops, leverage points, and systemic dynamics. What are the second and third-order effects?",
        "media": "Deconstruct framing, agenda-setting, and information control. What's emphasized? What's omitted?"
    }
    
    analysis_prompt = f"""Analyze the following event through a {lens.upper()} lens:

EVENT: {event}

{lens_prompts[lens]}

Provide:
1. KEY INSIGHTS: What does this lens reveal that others might miss?
2. ACTORS & INTERESTS: Who are the key players through this lens?
3. MECHANISMS: What specific processes or dynamics are at work?
4. PREDICTIONS: What does this lens suggest about future developments?
5. LIMITATIONS: What does this lens NOT explain well?

Be specific, evidence-based, and insightful."""
    
    return {
        "event": event,
        "lens": lens,
        "analysis": analysis_prompt,
        "note": "This is a prompt template. Connect to an LLM to generate actual analysis."
    }


# Register tools with MCP
@mcp.tool()
def deconstruct_claim(claim: str) -> dict:
    """Break down a claim into its core assumptions, supporting evidence, and implications.
    
    Args:
        claim: The statement, argument, or assertion to deconstruct
        
    Returns:
        A structured analysis containing assumptions, evidence requirements, and implications
    """
    return _deconstruct_claim(claim)


@mcp.tool()
def compare_positions(topic: str, positions: list[str] = None) -> dict:
    """Compare different perspectives, ideologies, or interpretations of a topic.
    
    Args:
        topic: The event, issue, or situation to analyze
        positions: Optional list of specific perspectives to compare
        
    Returns:
        A comparative analysis across multiple viewpoints
    """
    return _compare_positions(topic, positions)


@mcp.tool()
def apply_lens(event: str, lens: str) -> dict:
    """Analyze an event through a specific analytical lens.
    
    Args:
        event: The event, situation, or phenomenon to analyze
        lens: The analytical lens to apply
        
    Returns:
        Analysis of the event through the specified lens
    """
    return _apply_lens(event, lens)


def main():
    """Entry point for uvx installation."""
    mcp.run()


if __name__ == "__main__":
    main()
