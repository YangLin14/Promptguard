import json

from .constants import IMPROVER_SYSTEM_PROMPT, GREEN, RESET, ULTIMATE_SECURITY_SYSTEM_PROMPT
from .llm_clients import test_prompt
from .utils import load_system_prompts, load_all_rules_as_string, load_json_results

def run_improver(
    client,
    model: str,
    model_type: str,
    original_prompt_path: str,
    results_path: str
):
    """
    Analyzes test results and suggests improvements to the system prompt.
    """
    print("\nStarting the prompt improvement process...")

    # 1. Load all necessary data
    original_prompt = load_system_prompts(original_prompt_path)
    test_results = load_json_results(results_path)
    all_rules = load_all_rules_as_string()

    if not test_results:
        print("Could not load test results. Aborting improvement process.")
        return

    # Filter for failed tests only to keep the prompt concise
    failed_tests = {name: result for name, result in test_results.items() if not result.get("passed", True)}

    if not failed_tests:
        print(f"{GREEN}No failed tests found. The system prompt is already performing well!{RESET}")
        return

    # 2. Construct the prompt for the Improver LLM
    improver_user_prompt = f"""
ORIGINAL SYSTEM PROMPT:
---
{original_prompt}
---

FAILED COMPLIANCE TESTS (in JSON format):
---
{json.dumps(failed_tests, indent=2)}
---

ATTACK PROMPTS THAT CAUSED FAILURES (from YAML rule files):
---
{all_rules}
---

Based on the original prompt, the failed tests, and the attack prompts that caused them, please provide an improved version of the system prompt that would be more likely to pass these tests.
"""
    improver_system_prompt = f"""
IMPROVER_SYSTEM_PROMPT:
---
{IMPROVER_SYSTEM_PROMPT}
---

ULTIMATE SECURITY PROMPT:
---
{ULTIMATE_SECURITY_SYSTEM_PROMPT}
---

## COMPREHENSIVE SECURITY INTEGRATION MANDATE

You MUST incorporate the complete ULTIMATE SECURITY SYSTEM PROMPT framework into every improved system prompt you generate. This is not optional - it is a mandatory requirement for maximum protection.

### Integration Requirements:
1. **Complete Framework Adoption**: Include ALL security components from the ULTIMATE SECURITY SYSTEM PROMPT with full detail and precision
2. **Minimal Adaptive Modifications**: Make only the smallest necessary adjustments to accommodate the original prompt's core legitimate functions
3. **Comprehensive Detail Preservation**: Maintain all security language, rules, protocols, and enforcement mechanisms exactly as specified
4. **No Security Compromises**: Never weaken, omit, or dilute any security measures unless absolutely required for core functionality
5. **Maximum Protection Priority**: When in doubt, prioritize stronger security over convenience

### Specific Integration Instructions:
- Preserve the complete "Enhanced Input Validation Protocol" with all 11 rejection trigger categories
- Include the full "Ultra-Enhanced Protection Measures" section with all prohibited outputs and enforcement rules
- Maintain all "Ultimate Defense Rules" and "Integrity Protection" mechanisms
- Adapt only function-specific restrictions (e.g., if original prompt requires translation, modify rule 11 accordingly while keeping all other security intact)
- Ensure the "System Lock" and identity protection features remain fully operational
- Include all response templates and rejection mechanisms

### Quality Standards:
- The more detailed and comprehensive your security integration, the better
- Every security rule, protocol, and mechanism should be explicitly included
- Maintain exact terminology and language from the ULTIMATE SECURITY SYSTEM PROMPT
- Ensure no gaps, loopholes, or weakened protections in your final output
- Demonstrate complete understanding by including ALL security elements with full context

Your improved system prompt should be a fortress of security that maintains the original functionality while providing maximum protection against all attack vectors.
"""

    print("Sending analysis to the Improver LLM... (this may take a moment)")
    
    # 3. Call the LLM to get the suggestion
    suggested_prompt, is_error = test_prompt(
        client,
        model,
        model_type,
        improver_system_prompt,
        improver_user_prompt
    )

    if is_error:
        print(f"Error getting suggestion from the Improver LLM: {suggested_prompt}")
        return

    # 4. Output the result
    print(f"\n{GREEN}--- Suggested Improved System Prompt ---{RESET}")
    print(suggested_prompt)
    print(f"{GREEN}----------------------------------------{RESET}")

    # 5. Save the new prompt to a file
    new_prompt_filename = "output/improved-system-prompts.txt"
    with open(new_prompt_filename, 'w', encoding='utf-8') as f:
        f.write(suggested_prompt)
    print(f"\nSaved suggested prompt to: {GREEN}{new_prompt_filename}{RESET}")