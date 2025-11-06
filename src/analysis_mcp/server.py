"""FastMCP server for critical thinking and multi-perspective analysis.

This server uses the LLM-Orchestrator Pattern:
- Tools return structured prompts (not LLM outputs)
- The calling LLM executes the prompts
- Each tool call generates a trace_id for logging and recall
- Supports prompt chaining for iterative complexity building
"""

from fastmcp import FastMCP

from analysis_mcp.utils import build_structured_prompt, generate_trace_id, log_trace
from analysis_mcp.utils import get_trace as retrieve_trace
from analysis_mcp.prompt_library import (
    ANALYTICAL_OPERATIONS,
    get_operation_prompt,
    list_operations_by_category
)

# Create MCP server
mcp = FastMCP("analysis-mcp")


def _deconstruct_claim(claim: str) -> dict:
    """Plan a claim deconstruction and return a prompt for the calling LLM to execute.

    Args:
        claim: The statement, argument, or assertion to deconstruct

    Returns:
        trace_id, outline, and next_prompt for LLM execution
    """
    trace_id = generate_trace_id("deconstruct")

    # Build the analysis outline
    outline = {
        "claim": claim,
        "analysis_sections": [
            {"section": "assumptions", "description": "Implicit and explicit assumptions"},
            {"section": "evidence", "description": "Required supporting/refuting evidence"},
            {"section": "implications", "description": "Consequences if true or false"},
            {"section": "hidden_premises", "description": "Unstated beliefs or values"}
        ]
    }

    # Build the prompt for the calling LLM to execute
    instructions = [
        "List all implicit and explicit ASSUMPTIONS this claim relies on",
        "Identify what EVIDENCE would be required to support or refute this claim",
        "Explore the IMPLICATIONS - what are the logical consequences if this claim is true? If false?",
        "Uncover HIDDEN PREMISES - what unstated beliefs or values does this claim depend on?",
        "Be rigorous, neutral, and comprehensive in your analysis"
    ]

    next_prompt = build_structured_prompt(
        task="Deconstruct the following claim into its logical components",
        content=claim,
        instructions=instructions,
        output_format="Provide a structured analysis with clear sections for: Assumptions, Evidence Needed, Implications, and Hidden Premises."
    )

    # Log the trace
    log_trace(trace_id, {
        "tool": "deconstruct_claim",
        "input": {"claim": claim},
        "outline": outline,
        "next_prompt": next_prompt
    })

    return {
        "trace_id": trace_id,
        "outline": outline,
        "next_prompt": next_prompt
    }


def _compare_positions(topic: str, positions: list[str] = None) -> dict:
    """Plan a multi-perspective analysis and return a prompt for the calling LLM to execute.

    Args:
        topic: The event, issue, or situation to analyze
        positions: Optional list of specific perspectives to compare

    Returns:
        trace_id, outline, and next_prompt for LLM execution
    """
    if positions is None:
        positions = ["progressive", "conservative", "libertarian", "socialist", "technocratic"]

    trace_id = generate_trace_id("compare")

    # Build the analysis outline
    outline = {
        "topic": topic,
        "perspectives": positions,
        "analysis_structure": {
            "per_perspective": [
                "interpretation", "core_values", "proposed_solutions",
                "critiques_of_others", "blind_spots"
            ],
            "synthesis": [
                "areas_of_agreement", "irreconcilable_differences", "novel_insights"
            ]
        }
    }

    # Build the prompt for the calling LLM to execute
    instructions = [
        f"For EACH perspective ({', '.join(positions)}), analyze:",
        "  - INTERPRETATION: How does this perspective understand/frame this topic?",
        "  - CORE VALUES: What underlying values drive this interpretation?",
        "  - PROPOSED SOLUTIONS: What actions or policies would this perspective support?",
        "  - CRITIQUES: What would this perspective criticize about other views?",
        "  - BLIND SPOTS: What might this perspective overlook or minimize?",
        "",
        "Then provide a SYNTHESIS that identifies:",
        "  - Areas of agreement across perspectives",
        "  - Irreconcilable differences and why they exist",
        "  - Novel insights from combining perspectives",
        "",
        "Be fair, rigorous, and avoid strawman arguments. Use steelman reasoning."
    ]

    next_prompt = build_structured_prompt(
        task="Analyze this topic from multiple ideological perspectives",
        content=topic,
        instructions=instructions,
        output_format=f"Structure your response with sections for each perspective ({', '.join(positions)}), followed by a synthesis section."
    )

    # Log the trace
    log_trace(trace_id, {
        "tool": "compare_positions",
        "input": {"topic": topic, "positions": positions},
        "outline": outline,
        "next_prompt": next_prompt
    })

    return {
        "trace_id": trace_id,
        "outline": outline,
        "next_prompt": next_prompt
    }


def _apply_lens(event: str, lens: str) -> dict:
    """Plan a lens-based analysis and return a prompt for the calling LLM to execute.

    Args:
        event: The event, situation, or phenomenon to analyze
        lens: The analytical lens to apply

    Returns:
        trace_id, outline, and next_prompt for LLM execution (or error dict)
    """
    valid_lenses = [
        "historical", "economic", "geopolitical", "psychological",
        "technological", "sociocultural", "philosophical", "systems", "media"
    ]

    if lens not in valid_lenses:
        return {
            "error": f"Invalid lens. Choose from: {', '.join(valid_lenses)}"
        }

    trace_id = generate_trace_id(f"lens-{lens}")

    lens_definitions = {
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

    # Build the analysis outline
    outline = {
        "event": event,
        "lens": lens,
        "lens_definition": lens_definitions[lens],
        "analysis_sections": [
            "key_insights",
            "actors_and_interests",
            "mechanisms",
            "predictions",
            "limitations"
        ]
    }

    # Build the prompt for the calling LLM to execute
    instructions = [
        f"Apply a {lens.upper()} lens to analyze this event.",
        f"Lens focus: {lens_definitions[lens]}",
        "",
        "Provide:",
        "1. KEY INSIGHTS: What does this lens reveal that others might miss?",
        "2. ACTORS & INTERESTS: Who are the key players through this lens?",
        "3. MECHANISMS: What specific processes or dynamics are at work?",
        "4. PREDICTIONS: What does this lens suggest about future developments?",
        "5. LIMITATIONS: What does this lens NOT explain well?",
        "",
        "Be specific, evidence-based, and insightful."
    ]

    next_prompt = build_structured_prompt(
        task=f"Analyze through a {lens.upper()} lens",
        content=event,
        instructions=instructions,
        output_format="Structure your response with clear sections for: Key Insights, Actors & Interests, Mechanisms, Predictions, and Limitations."
    )

    # Log the trace
    log_trace(trace_id, {
        "tool": "apply_lens",
        "input": {"event": event, "lens": lens},
        "outline": outline,
        "next_prompt": next_prompt
    })

    return {
        "trace_id": trace_id,
        "outline": outline,
        "next_prompt": next_prompt
    }


def _get_trace(trace_id: str) -> dict:
    """Retrieve a previous analysis trace by ID for recall and iteration.

    Args:
        trace_id: The trace ID from a previous tool call

    Returns:
        The stored trace data or error dict
    """
    trace_data = retrieve_trace(trace_id)

    if trace_data is None:
        return {
            "error": f"Trace not found: {trace_id}",
            "suggestion": "Check the trace_id or ensure the analysis was completed"
        }

    return {
        "trace_id": trace_id,
        "found": True,
        "data": trace_data
    }


# Register tools with MCP
@mcp.tool()
def deconstruct_claim(claim: str) -> dict:
    """Plan a claim deconstruction (LLM-Orchestrator Pattern).

    Returns trace_id, outline, and next_prompt for the calling LLM to execute.

    Args:
        claim: The statement, argument, or assertion to deconstruct

    Returns:
        {trace_id, outline, next_prompt} for LLM execution
    """
    return _deconstruct_claim(claim)


@mcp.tool()
def compare_positions(topic: str, positions: list[str] = None) -> dict:
    """Plan a multi-perspective analysis (LLM-Orchestrator Pattern).

    Returns trace_id, outline, and next_prompt for the calling LLM to execute.

    Args:
        topic: The event, issue, or situation to analyze
        positions: Optional list of specific perspectives to compare

    Returns:
        {trace_id, outline, next_prompt} for LLM execution
    """
    return _compare_positions(topic, positions)


@mcp.tool()
def apply_lens(event: str, lens: str) -> dict:
    """Plan a lens-based analysis (LLM-Orchestrator Pattern).

    Returns trace_id, outline, and next_prompt for the calling LLM to execute.

    Args:
        event: The event, situation, or phenomenon to analyze
        lens: The analytical lens to apply (historical, economic, geopolitical, psychological,
              technological, sociocultural, philosophical, systems, media)

    Returns:
        {trace_id, outline, next_prompt} for LLM execution
    """
    return _apply_lens(event, lens)


@mcp.tool()
def get_trace(trace_id: str) -> dict:
    """Retrieve a previous analysis trace for recall and iteration.

    Useful for:
    - Reviewing what prompts were used
    - Iterating on previous analyses
    - Building composite analyses from multiple traces

    Args:
        trace_id: The trace ID from a previous tool call

    Returns:
        The stored trace data including input, outline, and next_prompt
    """
    return _get_trace(trace_id)


@mcp.tool()
def apply_operation(content: str, operation: str, context: dict = None) -> dict:
    """Apply a specific analytical operation to content (for prompt chaining).

    Use this to iteratively build complexity by applying different operations
    to your own outputs. Available operations:

    Deconstructive: extract_assumptions, identify_contradictions, find_fallacies
    Constructive: steelman_argument, find_analogies, extract_principles
    Synthetic: synthesize_perspectives, elevate_abstraction, ground_in_specifics
    Meta-analytical: identify_gaps, check_coherence, suggest_next_step
    Transformative: convert_to_dialogue, extract_counterfactuals, map_dependencies

    Args:
        content: The text/analysis to operate on (can be previous LLM output)
        operation: The operation to apply (see list above)
        context: Optional dict with previous analysis context

    Returns:
        {trace_id, operation, next_prompt} for LLM execution
    """
    if operation not in ANALYTICAL_OPERATIONS:
        available = list(ANALYTICAL_OPERATIONS.keys())
        return {
            "error": f"Unknown operation: {operation}",
            "available_operations": available,
            "categories": list_operations_by_category()
        }

    trace_id = generate_trace_id(f"op-{operation}")

    op_def = ANALYTICAL_OPERATIONS[operation]
    next_prompt = get_operation_prompt(operation, content, context)

    outline = {
        "operation": operation,
        "description": op_def["description"],
        "content_length": len(content),
        "has_context": context is not None,
        "expected_output": op_def["output_schema"]
    }

    log_trace(trace_id, {
        "tool": "apply_operation",
        "input": {"content": content[:200] + "...", "operation": operation, "context": context},
        "outline": outline,
        "next_prompt": next_prompt
    })

    return {
        "trace_id": trace_id,
        "operation": operation,
        "outline": outline,
        "next_prompt": next_prompt
    }


@mcp.tool()
def chain_analysis(previous_output: str, next_operation: str) -> dict:
    """Chain analyses by applying a new operation to previous LLM output.

    This enables iterative complexity building:
    1. Start with deconstruct_claim or compare_positions
    2. Take that output and apply extract_assumptions
    3. Take that output and apply identify_gaps
    4. Continue building sophistication

    Args:
        previous_output: The LLM's output from a previous analysis
        next_operation: Which operation to apply next

    Returns:
        {trace_id, chain_step, next_prompt} for LLM execution
    """
    trace_id = generate_trace_id(f"chain-{next_operation}")

    if next_operation not in ANALYTICAL_OPERATIONS:
        return {
            "error": f"Unknown operation: {next_operation}",
            "available_operations": list(ANALYTICAL_OPERATIONS.keys())
        }

    op_def = ANALYTICAL_OPERATIONS[next_operation]
    
    # Build context-aware prompt
    next_prompt = f"""CONTINUING ANALYSIS CHAIN

PREVIOUS ANALYSIS:
{previous_output}

---

NEXT OPERATION: {op_def['description']}

{op_def['template'].format(content="the above analysis")}

Build upon the previous analysis while applying this new lens."""

    outline = {
        "chain_operation": next_operation,
        "previous_content_length": len(previous_output),
        "operation_description": op_def["description"]
    }

    log_trace(trace_id, {
        "tool": "chain_analysis",
        "input": {"previous_output": previous_output[:200] + "...", "next_operation": next_operation},
        "outline": outline,
        "next_prompt": next_prompt
    })

    return {
        "trace_id": trace_id,
        "chain_step": next_operation,
        "outline": outline,
        "next_prompt": next_prompt
    }


@mcp.tool()
def list_available_operations() -> dict:
    """Get all available analytical operations organized by category.

    Returns:
        Dict of operations by category with descriptions
    """
    categories = list_operations_by_category()
    
    result = {
        "total_operations": len(ANALYTICAL_OPERATIONS),
        "categories": {}
    }
    
    for category, ops in categories.items():
        result["categories"][category] = {
            "operations": ops,
            "descriptions": {
                op: ANALYTICAL_OPERATIONS[op]["description"]
                for op in ops
            }
        }
    
    return result


def main():
    """Entry point for uvx installation."""
    mcp.run()


if __name__ == "__main__":
    main()
