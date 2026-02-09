"""Behavioral tests for xAI provider."""

import pytest

try:
    from amplifier_core.validation.behavioral import ProviderBehaviorTests

    class TestXAIProviderBehavior(ProviderBehaviorTests):
        """Run standard provider behavioral tests."""

except ImportError:
    pytest.skip("amplifier-core validation not available", allow_module_level=True)
