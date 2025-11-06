"""Prompt library for composable analytical operations."""

from typing import Any


# Core analytical operations (micro-prompts)
ANALYTICAL_OPERATIONS = {
    # Deconstructive operations
    "extract_assumptions": {
        "description": "Extract all implicit and explicit assumptions from the text",
        "template": "Identify every assumption in the following text. For each, note whether it's implicit or explicit, and assess its validity:\n\n{content}",
        "output_schema": ["assumption", "type", "validity_assessment"]
    },
    
    "identify_contradictions": {
        "description": "Find internal contradictions or tensions in the argument",
        "template": "Analyze the following text for internal contradictions, logical tensions, or claims that conflict with each other:\n\n{content}",
        "output_schema": ["contradiction_pair", "severity", "resolution_options"]
    },
    
    "find_fallacies": {
        "description": "Identify logical fallacies and rhetorical manipulation",
        "template": "Identify any logical fallacies, rhetorical tricks, or manipulative techniques in this text. For each, explain the fallacy and its effect:\n\n{content}",
        "output_schema": ["fallacy_type", "instance", "effect"]
    },
    
    # Constructive operations
    "steelman_argument": {
        "description": "Build the strongest possible version of the argument",
        "template": "Construct the strongest, most defensible version of the argument presented in this text. Address weaknesses and add supporting evidence:\n\n{content}",
        "output_schema": ["strengthened_claim", "added_evidence", "addressed_weaknesses"]
    },
    
    "find_analogies": {
        "description": "Identify relevant analogies and precedents",
        "template": "Find historical, scientific, or conceptual analogies that illuminate the following content. Explain how each analogy applies:\n\n{content}",
        "output_schema": ["analogy", "similarity", "key_difference", "insight"]
    },
    
    "extract_principles": {
        "description": "Derive universal principles or patterns",
        "template": "From the following text, extract general principles, patterns, or rules that could apply beyond this specific case:\n\n{content}",
        "output_schema": ["principle", "evidence", "scope_of_application"]
    },
    
    # Synthetic operations
    "synthesize_perspectives": {
        "description": "Merge multiple viewpoints into a coherent synthesis",
        "template": "Synthesize the following perspectives into a coherent framework that preserves valid insights from each:\n\n{content}",
        "output_schema": ["integrated_framework", "preserved_insights", "resolved_tensions"]
    },
    
    "elevate_abstraction": {
        "description": "Raise the analysis to a higher level of abstraction",
        "template": "Analyze the following at a higher level of abstraction. What broader patterns, systems, or theories does this exemplify?\n\n{content}",
        "output_schema": ["broader_pattern", "systemic_context", "theoretical_framework"]
    },
    
    "ground_in_specifics": {
        "description": "Add concrete examples and specific instances",
        "template": "Ground the following abstract analysis in specific, concrete examples and real-world instances:\n\n{content}",
        "output_schema": ["abstract_claim", "concrete_examples", "real_world_cases"]
    },
    
    # Meta-analytical operations
    "identify_gaps": {
        "description": "Find what's missing from the analysis",
        "template": "Identify gaps, omissions, and unexplored angles in this analysis. What perspectives or evidence are missing?\n\n{content}",
        "output_schema": ["gap_type", "missing_element", "why_it_matters"]
    },
    
    "check_coherence": {
        "description": "Verify logical consistency across the analysis",
        "template": "Check this analysis for internal coherence. Do all parts logically connect? Are there inconsistencies?\n\n{content}",
        "output_schema": ["coherence_score", "strong_connections", "weak_points"]
    },
    
    "suggest_next_step": {
        "description": "Recommend the next analytical operation",
        "template": "Given this analysis, recommend the next analytical step that would deepen understanding or address weaknesses:\n\n{content}",
        "output_schema": ["recommended_operation", "rationale", "expected_insight"]
    },
    
    # Transformative operations
    "convert_to_dialogue": {
        "description": "Reframe as a Socratic dialogue",
        "template": "Reframe the following analysis as a Socratic dialogue between two thinkers exploring the topic:\n\n{content}",
        "output_schema": ["dialogue_format"]
    },
    
    "extract_counterfactuals": {
        "description": "Generate what-if scenarios",
        "template": "Generate counterfactual scenarios: what would change if key assumptions or conditions were different?\n\n{content}",
        "output_schema": ["original_condition", "altered_condition", "predicted_outcome"]
    },
    
    "map_dependencies": {
        "description": "Chart logical and causal dependencies",
        "template": "Map the logical and causal dependencies in this analysis. What depends on what? What are the critical nodes?\n\n{content}",
        "output_schema": ["dependency_graph", "critical_nodes", "cascading_effects"]
    }
}


def get_operation_prompt(operation: str, content: str, context: dict[str, Any] = None) -> str:
    """Get a formatted prompt for a specific analytical operation.
    
    Args:
        operation: The operation key from ANALYTICAL_OPERATIONS
        content: The content to analyze
        context: Optional context from previous operations
        
    Returns:
        Formatted prompt string
    """
    if operation not in ANALYTICAL_OPERATIONS:
        raise ValueError(f"Unknown operation: {operation}. Available: {list(ANALYTICAL_OPERATIONS.keys())}")
    
    op = ANALYTICAL_OPERATIONS[operation]
    prompt = op["template"].format(content=content)
    
    if context:
        context_str = "\n\nPREVIOUS ANALYSIS CONTEXT:\n"
        for key, value in context.items():
            context_str += f"- {key}: {value}\n"
        prompt = context_str + "\n" + prompt
    
    return prompt


def list_operations_by_category() -> dict[str, list[str]]:
    """Get operations organized by category."""
    return {
        "deconstructive": ["extract_assumptions", "identify_contradictions", "find_fallacies"],
        "constructive": ["steelman_argument", "find_analogies", "extract_principles"],
        "synthetic": ["synthesize_perspectives", "elevate_abstraction", "ground_in_specifics"],
        "meta_analytical": ["identify_gaps", "check_coherence", "suggest_next_step"],
        "transformative": ["convert_to_dialogue", "extract_counterfactuals", "map_dependencies"]
    }
