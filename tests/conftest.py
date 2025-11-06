"""Test configuration and fixtures."""

import pytest


@pytest.fixture
def sample_event():
    """Sample event for testing."""
    return "Congress passes AI safety regulation bill"


@pytest.fixture
def sample_claim():
    """Sample claim for testing."""
    return "Social media algorithms amplify polarization"


@pytest.fixture
def all_lenses():
    """List of all valid analytical lenses."""
    return [
        "historical", "economic", "geopolitical", "psychological",
        "technological", "sociocultural", "philosophical", "systems", "media"
    ]
