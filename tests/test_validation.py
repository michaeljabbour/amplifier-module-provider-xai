"""Structural validation tests for xAI provider."""

import pytest

try:
    from amplifier_core.validation.structural import ProviderStructuralTests

    class TestXAIProviderStructural(ProviderStructuralTests):
        """Run standard provider structural tests."""

except ImportError:
    pytest.skip("amplifier-core validation not available", allow_module_level=True)
