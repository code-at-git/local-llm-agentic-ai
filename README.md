# Universal Local LLM Agentic AI Engine (Zero-Hardcode Architecture)

A pure Python, configuration-driven autonomous agent execution loop. This framework decouples business logic, API protocol design, text parsing targets, and inference steering patterns entirely from core software logic—exposing an adaptable engine that solves any domain problem purely by reading a dynamic `.yaml` manifest.

---

## 1. Engine Core Purpose
Traditional LLM integration layers hardcode prompts, hardcode tool dictionaries, and hardcode function signatures into scripts. If you change a variable key name or pivot from Finance to DevOps, the script breaks.

This Universal Engine solves that limitation entirely. It acts as an abstract state engine that exposes execution mechanisms (Memory, Network Gateway, JSON-Schema Constraints) to a local model via Ollama. The system identity, business context, API bindings, structural regex properties, and response JSON formats are loaded fully at runtime.

---

## 2. Core Agentic AI Concepts Addressed

* Autonomy & Goal-Oriented Behavior: Instead of relying on a human to orchestrate a linear pipeline, the agent ingests a high-level objective and continuously steps through reasoning patterns to choose what steps to execute next.
* The ReAct Framework (Reason + Act): The model structures its inner cognitive path into a strict tuple block:
  - Thought: Analyzing the history log context array to evaluate current task progress.
  - Action: Selecting a targeted tool mapping hook to manipulate the environment.
  - Observation: Capturing raw data responses straight back into working memory.
* Tool Usage & Real-World Interaction: Connects straight to external world states. The data collection isn't hardcoded; rather, the network engine translates parameters directly into proper query strings (GET) or payload streams (POST, PUT, etc.) automatically based on method types defined in the configuration file.
* Adaptive Memory Learning: Every loop execution appends detailed telemetry snapshots into a history stream block. The local model reviews exactly why previous steps failed or worked, correcting mistakes dynamically over future steps.
* Constrained Token Steering: Leverages Ollama’s structured format parsing engine. By dynamically updating json-schema definitions with registered tools at runtime, it filters out invalid options, mathematically preventing local models from hallucinating wrong tool strings.

---

## 3. Core Agentic AI Requirements & Technical Implementations

This architecture was built from the ground up to fulfill your five foundational pillars of true autonomous software engineering:

### 1. Autonomy and Goal-Oriented Behavior
* Requirement: Define objectives and take steps toward achieving them without human intervention.
* Implementation: The framework is governed by a non-linear ReAct (Reason + Act) loop. The engine loads a generic, high-level objective string from the configuration file. It continuously assesses the global status mapping on its own, dynamically breaking down the primary directive into tactical steps without requiring hardcoded programmatic branching.

### 2. Tool Usage
* Requirement: Connect with APIs, software, databases, and other tools to perform tasks automatically.
* Implementation: The tools_config list acts as a fully decoupled registry hydrator. It registers any external network endpoint pattern, security authorization matrix, or transport configuration dynamically at initialization. This allows you to expose totally different data services or software systems instantly by updating the configuration profile.

### 3. Adaptive Learning
* Requirement: Learn from experience, adjusting strategies and actions to handle complex or changing environments.
* Implementation: Layer 6 (Continuous Feedback Memory) maintains a stateful execution ledger. Each iteration converts the agent's prior thoughts, actions, parameters, and environmental feedback into an organized contextual array. If an API returns an operational failure code, the local model analyzes the error signature within its history logs, alters its analytical strategy, and dynamically attempts a self-corrected approach in the following step.

### 4. Environment Interaction
* Requirement: Collect real-time data to understand and respond to its surroundings effectively.
* Implementation: The Network Gateway Driver (Layer 3) executes live outbound I/O transactions directly against your surrounding endpoints. It dynamically intercepts environmental anomalies, state changes, or server telemetry metrics, feeding this live telemetry straight back into the cognitive loop so the engine adapts to real-world infrastructure fluctuations as they happen.

### 5. Action Execution
* Requirement: Perform tasks directly (booking flights, managing workflows, running code) rather than just providing recommendations.
* Implementation: The engine actively executes mutations rather than outputting passive text recommendations. By separating network logic protocols, it converts model selections into live execution steps. GET parameters are mapped as URL queries, while POST, PUT, or PATCH updates are serialized straight into HTTP body payload streams. The loop only halts once the mathematical validation constraints force the model to explicitly call the designated termination_tool function.

---

## 4. Structural Engine Architecture

The engine is engineered across six decoupled abstraction layers:

```text
           +--------------------------------------------+
           |           Command-Line Entry-Point         |
           |          (python engine.py --config)       |
           +--------------------------------------------+
                                 |
                                 v
           +--------------------------------------------+
           |     Layer 1: Runtime Config Hydrator       |
           |  - Loads System Settings, Prompts, Tools   |
           +--------------------------------------------+
                                 |
                                 v
           +--------------------------------------------+
           |     Layer 2: Tool Registry Optimizer       |
           |  - Populates Action Mappings               |
           |  - Generates Dynamic Schema Enum Pools     |
           +--------------------------------------------+
                                 |
        +------------------------+------------------------+
        |                                                 |
        v                                                 v
+-------------------------------+                 +-------------------------------+
| Layer 4: Inference Router     |                 | Layer 3: Network Gateway      |
| - Connects to local Ollama    |                 | - Builds REST Requests        |
| - Enforces strict JSON Schema | <--- [ReAct] -> | - Routes GET Query Arguments  |
| - Maps Layer 5 Key Parsing    |     Loop        | - Serializes POST Body Streams|
+-------------------------------+                 +-------------------------------+
        |                                                 |
        +------------------------+------------------------+
                                 |
                                 v
           +--------------------------------------------+
           |   Layer 6: Continuous Feedback Memory      |
           |  - Tracks Step Logs, Thoughts, Metrics     |
           |  - Halts Loop on Goal Completion Target    |
           +--------------------------------------------+
```

---

## 5. Operational Usage

### Prerequisites
Ensure your local loopback infrastructure server environments are initialized:

    # Verify your local Ollama port router is active
    curl http://localhost:11434

    # Ensure you have your target tiny model weights pulled locally
    ollama pull llama3.2:3b
    ollama pull qwen2.5:1.5b

### Execution Strategy

## 1. Runtime Terminal Invocation Index
To test the universal scalability of your zero-hardcode architecture across various models and problems, run the following commands sequentially:

```bash
# Profile 1: Financial Ledger Auditor Loop (Model: llama3.2:3b)
python engine.py --config config/portfolio_config.yaml

# Profile 2: DevOps SRE Cluster Repair Loop (Model: qwen2.5:1.5b)
python engine.py --config config/devops_config.yaml

# Profile 3: Secure Source Code Security Review Trace (Model: qwen2.5-coder:1.5b)
python engine.py --config config/code_audit_config.yaml  

# Profile 4: CMS Copywriting and Syndication Pipeline (Model: smollm2:1.7b)
python engine.py --config config/marketing_config.yaml  

# Profile 5: Restored Two-Tool Financial Risk Rebalancer (Model: llama3.2:3b)
python engine.py --config config/stock_rebalance_config.yaml
```

---

## 2. Multi-Domain Verification Metrics

### Profile 1: Financial Ledger Auditor (`portfolio_config.yaml`)
*   **Active Local Model:** `llama3.2:3b`
*   **Target Objective:** Extract client balances and evaluate asset risk classification data metrics.
*   **ReAct Loop Execution:**
    1.  The agent hits the mock server's `GET /api/v1/ledger` route passing `{"customer_id": "4821"}`.
    2.  It parses the resulting moderate-risk profile parameters, crypto assets array, and historical return lists.
    3.  It successfully confirms completion by triggering the termination sequence `FINAL_ANSWER`, passing a compiled report payload.

### Profile 2: DevOps SRE Cluster Repair Monitor (`devops_config.yaml`)
*   **Active Local Model:** `qwen2.5:1.5b`
*   **Target Objective:** Audit cluster syslogs, hunt down service failures, and force-recycle crashed nodes.
*   **ReAct Loop Execution:**
    1.  The agent calls `GET /metrics/logs`, reads the telemetry payload, and isolates a `"CRITICAL_STACK_OVERFLOW_EXCEPTION"` error signature.
    2.  It dynamically adapts its operational strategy and dispatches an outbound mutation request via `POST /actions/reboot` with an explicit JSON body payload `{"target_node": "node-alpha-4", "force": true}`.
    3.  Upon receiving a success receipt confirming exceptions have been cleared, it terminates the script via `RESOLVED_CLOSE`.

### Profile 3: Automated Source Code Security Reviewer (`code_audit_config.yaml`)
*   **Active Local Model:** `qwen2.5-coder:1.5b`
*   **Target Objective:** Audit active repository source code diff logs for critical injection vulnerabilities.
*   **ReAct Loop Execution:**
    1.  The model hits `GET /git/pulls?pull_request_id=PR-1092` to capture the raw diff repository string patch.
    2.  It parses custom JSON dictionary keys (`vulnerability_analysis`, `selected_operation`, `payload_data`) completely specified by the configuration file rules.
    3.  It runs deep code trace reviews over file updates before executing a final secure design sign-off matrix via `COMPILE_AUDIT_REPORT`.

### Profile 4: Smart Content Syndication CMS Pipeline (`marketing_config.yaml`)
*   **Active Local Model:** `smollm2:1.7b`
*   **Target Objective:** Extract audience constraints, synthesize targeted promotional copy variations, and post to web queues.
*   **ReAct Loop Execution:**
    1.  The agent queries copywriting requirements from `GET /marketing/briefs`, extracting target demographics, mandatory keyword lists, and a hard maximum length threshold of 150 characters.
    2.  It auto-generates text variants adhering tightly to the campaign brief parameters without human intervention.
    3.  It publishes the generated marketing copy array down to active staging queues using the terminal action hook `SYNDICATE_COMPLETE`.

### Profile 5: Restored Two-Tool Financial Risk Rebalancer (`stock_rebalance_config.yaml`)
*   **Active Local Model:** `llama3.2:3b`
*   **Target Objective:** Extract allocations, pass them to risk analytics nodes, and output asset rebalancing vectors.
*   **ReAct Loop Execution:**
    1.  The agent checks client holdings data via `GET /api/v1/ledger?customer_id=4821`.
    2.  It routes the raw balance metrics straight into a secondary pipeline endpoint by dispatching a mutation payload via `POST /api/v1/analytics`.
    3.  It processes the standard deviation, variance scores, and recommended adjustments returned by the API to output a final asset allocation sheet to the system via `FINAL_ANSWER`.

---

## 3. Core Engine Architecture Validation Results

*   **100% Parameter Mapped Integrity:** The Python engine source code successfully processed zero-hardcoded workflows. It re-mapped tracking logic parameters on the fly, translating simple keys (`thought`, `action`, `input`) or custom programmer schemas (`vulnerability_analysis`, `selected_operation`) with zero internal script alterations.
*   **Zero-Hallucination Enum Pools:** Dynamically updating your response schema's validation enum strings from your active tool declarations completely blocks small local models from generating raw, conversational text strings instead of precise function indicators.
*   **Universal Protocol Gateway Router:** Layer 3 cleanly executed the HTTP method protocols. Query arguments were appended as parameters on `GET` lookups, and state variations were nested directly within HTTP body payload streams on `POST` requests, without corrupting endpoints or path routes.

## 6. Future Roadmap Extensions

1. Sandbox Isolation Compute Core: Wrap execution tooling inside an abstract runtime container engine (e.g., Docker Python SDK) to enable the agent to compile files, run shell execution strings, and debug terminal operations safely without affecting the host environment.
2. Human-In-The-Loop Verification Hooks: Introduce an authorization flag parameter inside the configuration file manifest (require_approval: true). If triggered, the engine will write a pause state, serialize data states, and wait for human terminal confirmation input before executing specific critical tools.
3. Vector Store Memory Anchoring: Upgrade long-term memory retrieval beyond plain stringified tracking logs by linking to a local Vector database instance. This will allow the engine to index historical executions across different sessions to optimize tool selection over time.
