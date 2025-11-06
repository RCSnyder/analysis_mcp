"""Integration tests for tool chaining and workflows."""

import pytest
from analysis_mcp.server import _deconstruct_claim, _compare_positions, _apply_lens


class TestWorkflowIntegration:
    """Test realistic analysis workflows."""
    
    def test_full_analysis_pipeline(self, sample_event):
        """Test a complete analysis workflow."""
        # Step 1: Deconstruct
        event_as_claim = f"Event: {sample_event}"
        deconstruct_result = _deconstruct_claim(event_as_claim)
        assert "analysis" in deconstruct_result
        
        # Step 2: Compare perspectives
        compare_result = _compare_positions(sample_event)
        assert len(compare_result["perspectives"]) > 0
        
        # Step 3: Apply multiple lenses
        lenses = ["economic", "political", "technological"]
        lens_results = []
        for lens in lenses:
            # Using geopolitical instead of political since that's what we have
            actual_lens = "geopolitical" if lens == "political" else lens
            result = _apply_lens(sample_event, actual_lens)
            assert "error" not in result
            lens_results.append(result)
        
        assert len(lens_results) == 3
    
    def test_multi_lens_analysis(self, sample_claim, all_lenses):
        """Test applying all lenses to same event."""
        results = {}
        for lens in all_lenses:
            result = _apply_lens(sample_claim, lens)
            assert "error" not in result
            results[lens] = result
        
        assert len(results) == len(all_lenses)
        # Verify each lens has unique analysis approach
        analyses = [r["analysis"] for r in results.values()]
        assert len(set(analyses)) == len(analyses)  # All unique
    
    def test_comparative_analysis_workflow(self, sample_event):
        """Test comparing different ideological perspectives."""
        positions = ["progressive", "conservative", "libertarian"]
        result = _compare_positions(sample_event, positions=positions)
        
        assert result["topic"] == sample_event
        assert result["perspectives"] == positions
        assert "INTERPRETATION" in result["analysis"]
        assert "SYNTHESIS" in result["analysis"]
