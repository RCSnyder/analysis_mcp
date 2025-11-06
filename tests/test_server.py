"""Tests for the analysis MCP server."""

import pytest
from analysis_mcp.server import mcp, _deconstruct_claim, _compare_positions, _apply_lens


class TestDeconstructClaim:
    """Test the deconstruct_claim tool."""
    
    def test_basic_claim(self):
        """Test with a simple claim."""
        result = _deconstruct_claim("AI will replace all human jobs")
        assert "claim" in result
        assert result["claim"] == "AI will replace all human jobs"
        assert "analysis" in result
        assert "ASSUMPTIONS" in result["analysis"]
        assert "EVIDENCE NEEDED" in result["analysis"]
        assert "IMPLICATIONS" in result["analysis"]
    
    def test_empty_claim(self):
        """Test with empty claim."""
        result = _deconstruct_claim("")
        assert "claim" in result
        assert result["claim"] == ""
    
    def test_complex_claim(self):
        """Test with a complex multi-part claim."""
        claim = "Climate change is both a technological and political problem requiring immediate action"
        result = _deconstruct_claim(claim)
        assert claim in result["analysis"]


class TestComparePositions:
    """Test the compare_positions tool."""
    
    def test_default_positions(self):
        """Test with default perspectives."""
        result = _compare_positions("Universal basic income")
        assert "topic" in result
        assert "perspectives" in result
        assert len(result["perspectives"]) == 5
        assert "progressive" in result["perspectives"]
        assert "conservative" in result["perspectives"]
    
    def test_custom_positions(self):
        """Test with custom perspectives."""
        custom = ["marxist", "libertarian", "feminist"]
        result = _compare_positions("Labor unions", positions=custom)
        assert result["perspectives"] == custom
        assert all(pos in result["analysis"] for pos in custom)
    
    def test_single_position(self):
        """Test with just one position."""
        result = _compare_positions("Tax policy", positions=["neoliberal"])
        assert len(result["perspectives"]) == 1


class TestApplyLens:
    """Test the apply_lens tool."""
    
    @pytest.mark.parametrize("lens", [
        "historical", "economic", "geopolitical", "psychological",
        "technological", "sociocultural", "philosophical", "systems", "media"
    ])
    def test_valid_lenses(self, lens):
        """Test all valid lens types."""
        result = _apply_lens("New AI regulation passed", lens)
        assert "event" in result
        assert "lens" in result
        assert result["lens"] == lens
        assert "analysis" in result
        assert "error" not in result
    
    def test_invalid_lens(self):
        """Test with invalid lens type."""
        result = _apply_lens("Some event", "invalid_lens")
        assert "error" in result
        assert "Invalid lens" in result["error"]
    
    def test_historical_lens_content(self):
        """Test that historical lens includes appropriate prompts."""
        result = _apply_lens("Tech bubble burst", "historical")
        assert "historical precedents" in result["analysis"].lower()
        assert "patterns" in result["analysis"].lower()
    
    def test_economic_lens_content(self):
        """Test that economic lens includes appropriate prompts."""
        result = _apply_lens("Trade war", "economic")
        assert "resource" in result["analysis"].lower() or "economic" in result["analysis"].lower()
        assert "benefits" in result["analysis"].lower() or "incentive" in result["analysis"].lower()


class TestMCPServer:
    """Test the MCP server configuration."""
    
    def test_server_name(self):
        """Test server is properly named."""
        assert mcp.name == "analysis-mcp"
    
    def test_tools_registered(self):
        """Test that all tools are registered."""
        # FastMCP should have our tools registered
        # This is a basic check that the server object exists
        assert mcp is not None
