# amplifier-module-provider-xai

xAI (Grok) provider module for Amplifier.

## Installation

```bash
uv tool install git+https://github.com/michaeljabbour/amplifier-module-provider-xai
```

## Configuration

Set your xAI API key:
```bash
export XAI_API_KEY=xai-...
```

In your bundle:
```yaml
providers:
  - module: provider-xai
    source: git+https://github.com/michaeljabbour/amplifier-module-provider-xai@main
    config:
      default_model: grok-3
```

## Supported Models

| Model | Context | Output | Capabilities |
|-------|---------|--------|-------------|
| grok-3 | 131072 | 131072 | tools, streaming, reasoning |
| grok-3-mini | 131072 | 131072 | tools, streaming |
| grok-3-fast | 131072 | 131072 | tools, streaming |
| grok-2 | 131072 | 32768 | tools, streaming |
| grok-vision-beta | 8192 | 4096 | tools, vision |
