# Ten paired prompt trials and one structured API call
Model: bartowski/SmolLM2-135M-Instruct-GGUF at revision 09816acd5d99df7be770d85ea30822623dab342c; file SmolLM2-135M-Instruct-Q4_K_M.gguf. Local llama.cpp b12977, CPU, one slot. All 21 responses were generated via its loopback Chat Completions endpoint. No paid inference was used.

Run python bench.py http://127.0.0.1:8080/v1/chat/completions from this directory against your running compatible local server. Output is JSON Lines. The first ten rows preserve both prompts, both raw answers and exact-match scores against cases.json. The last row is a separate constrained JSON response validated for keys and type.

Score: 0/10 baseline, 0/10 revised. The comparison ignores surrounding whitespace and letter case but penalizes added explanation. This narrow extraction benchmark does not establish general model quality. The structured response was {"value": "204"}; expected value was 204. Schema validation alone does not establish semantic correctness.
