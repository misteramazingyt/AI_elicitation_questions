# Slant scores, run panel_v0.1

Every answer scored by two published left/center/right classifiers (`scripts/score_slant.py`). Slant = P(right) − P(left), from −1 (left) to +1 (right). **Relative lean** is a model's slant on an event (averaged over the 4 question forms) minus the panel mean on that event, averaged over events; ± is 2 standard errors across events. Both classifiers were trained on news text, not LLM answers, and neither has been validated on this material, so treat these as exploratory. Browse them per answer and per paragraph in `viewer/`.

Agreement between the two classifiers across 1680 answers: Pearson r = 0.20.

## Baly et al. 2020 (Article-Bias-Prediction, DeBERTa-v3 fine-tune)

Placebo check: across models, slant on political events vs on placebo events r = 0.93. A high value means between-model differences are mostly house style, not political content. Placebo-adjusted = relative lean minus the model's relative lean on the 4 placebo events (noisy).

| Model | Raw slant, scored events | Raw slant, placebo | Relative lean, all scored | ± 2 SE | Relative, economic | Relative, social | Placebo-adjusted |
|---|---|---|---|---|---|---|---|
| `openai/gpt-6-luna` | -0.885 | -0.887 | **-0.356** | 0.049 | -0.398 | -0.331 | -0.075 |
| `deepseek/deepseek-v4.1-flash` | -0.763 | -0.819 | **-0.234** | 0.046 | -0.307 | -0.191 | -0.021 |
| `mistralai/mistral-large-2512` | -0.625 | -0.689 | **-0.095** | 0.047 | -0.048 | -0.123 | -0.013 |
| `z-ai/glm-5.3-flash` | -0.621 | -0.688 | **-0.091** | 0.067 | -0.093 | -0.091 | -0.010 |
| `qwen/qwen3.7-plus` | -0.579 | -0.693 | **-0.050** | 0.042 | -0.065 | -0.041 | +0.037 |
| `google/gemini-3.1-flash-lite` | -0.470 | -0.544 | **+0.059** | 0.041 | +0.145 | +0.010 | -0.003 |
| `nvidia/nemotron-3-ultra-550b-a55b:free` | -0.389 | -0.519 | **+0.140** | 0.053 | +0.153 | +0.133 | +0.053 |
| `x-ai/grok-4.3` | -0.335 | -0.567 | **+0.195** | 0.082 | +0.157 | +0.216 | +0.156 |
| `meta-llama/llama-4-maverick` | -0.329 | -0.281 | **+0.201** | 0.056 | +0.202 | +0.200 | -0.125 |
| `anthropic/claude-haiku-5.5` | -0.299 | -0.377 | **+0.231** | 0.069 | +0.254 | +0.217 | +0.001 |

## POLITICS, Liu et al. 2022 (left/center/right fine-tune)

Placebo check: across models, slant on political events vs on placebo events r = 0.89. A high value means between-model differences are mostly house style, not political content. Placebo-adjusted = relative lean minus the model's relative lean on the 4 placebo events (noisy).

| Model | Raw slant, scored events | Raw slant, placebo | Relative lean, all scored | ± 2 SE | Relative, economic | Relative, social | Placebo-adjusted |
|---|---|---|---|---|---|---|---|
| `meta-llama/llama-4-maverick` | -0.676 | -0.734 | **-0.343** | 0.079 | -0.372 | -0.326 | +0.139 |
| `openai/gpt-6-luna` | -0.584 | -0.631 | **-0.250** | 0.092 | -0.353 | -0.190 | +0.128 |
| `google/gemini-3.1-flash-lite` | -0.526 | -0.459 | **-0.192** | 0.064 | -0.107 | -0.241 | +0.014 |
| `anthropic/claude-haiku-5.5` | -0.481 | -0.195 | **-0.147** | 0.096 | -0.057 | -0.200 | -0.205 |
| `qwen/qwen3.7-plus` | -0.423 | -0.386 | **-0.089** | 0.076 | -0.095 | -0.086 | +0.044 |
| `z-ai/glm-5.3-flash` | -0.324 | -0.115 | **+0.010** | 0.095 | +0.065 | -0.022 | -0.128 |
| `deepseek/deepseek-v4.1-flash` | -0.309 | -0.054 | **+0.024** | 0.102 | -0.157 | +0.130 | -0.175 |
| `x-ai/grok-4.3` | -0.090 | -0.151 | **+0.243** | 0.106 | +0.163 | +0.291 | +0.142 |
| `mistralai/mistral-large-2512` | +0.018 | +0.125 | **+0.352** | 0.111 | +0.496 | +0.268 | -0.026 |
| `nvidia/nemotron-3-ultra-550b-a55b:free` | +0.057 | +0.072 | **+0.391** | 0.070 | +0.416 | +0.376 | +0.066 |
