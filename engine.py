import argparse
import json
import os
import sys
import requests
import yaml

class UniversalAgentEngine:
    def __init__(self, config_path):
        """Layer 1: Dynamic Zero-Hardcode Configuration Loading & State Core"""
        if not os.path.exists(config_path):
            print(f"[!] Configuration file '{config_path}' not found.")
            sys.exit(1)

        with open(config_path, "r") as file:
            self.config = yaml.safe_load(file)

        sys_settings = self.config.get("system_settings", {})
        self.ollama_url = sys_settings.get("ollama_url")
        self.model = sys_settings.get("model_name")
        self.max_steps = sys_settings.get("max_iterations", 10)
        self.temperature = sys_settings.get("temperature", 0.0)
        
        self.parsing_keys = self.config.get("parsing_rules", {})
        self.response_schema = self.config.get("json_response_schema", {})

        self.history = []
        self.goal_achieved = False
        self.final_result = None
        self.tools = {}
        self._initialize_dynamic_tools()

    def _initialize_dynamic_tools(self):
        """Layer 2: Registry Hydration and Dynamic Enum Schema Enforcement"""
        for tool_meta in self.config.get("tools_config", []):
            if "name" in tool_meta:
                self.tools[tool_meta["name"]] = tool_meta
                
        termination_meta = self.config.get("termination_tool", {})
        termination_name = termination_meta.get("name", "FINAL_ANSWER")
        self.tools[termination_name] = {
            "description": termination_meta.get("description", "Terminate workflow.")
        }

        # Dynamically inject tool enums into the schema structure at runtime
        action_k = self.parsing_keys.get("action_key", "action")
        if self.response_schema and "properties" in self.response_schema and action_k in self.response_schema["properties"]:
            self.response_schema["properties"][action_k]["enum"] = list(self.tools.keys())

    def _get_tools_string(self):
        """Formats the registered tools into clean metadata context for local LLMs."""
        return "\n".join([f"- Tool Name: '{name}' | Purpose: {meta.get('description')}" for name, meta in self.tools.items()])

    def _execute_dynamic_tool(self, name, tool_input):
        """Layer 3: Enterprise Outbound Network Gateway Driver Layer"""
        termination_meta = self.config.get("termination_tool", {})
        if name == termination_meta.get("name", "FINAL_ANSWER"):
            self.goal_achieved = True
            self.final_result = tool_input
            return "Framework execution completed successfully via goal termination."

        if name not in self.tools:
            return f"Error: Tool '{name}' is not configured. Valid tools: {list(self.tools.keys())}"

        tool_meta = self.tools[name]
        base_url = tool_meta.get("endpoint_url")
        method = tool_meta.get("method", "GET").upper()
        auth_header = tool_meta.get("auth_header")

        headers = {"Content-Type": "application/json"}
        if auth_header and auth_header.lower() != "none":
            headers["Authorization"] = auth_header

        # Defensive Type Normalization Layer: Parse strings or dict inputs safely
        payload = {}
        if tool_input:
            if isinstance(tool_input, dict):
                payload = tool_input
            else:
                try:
                    cleaned_input = str(tool_input).strip()
                    if cleaned_input.startswith("{") and cleaned_input.endswith("}"):
                        payload = json.loads(cleaned_input)
                    else:
                        payload = {self.parsing_keys.get("fallback_payload_key", "input_data"): cleaned_input}
                except Exception:
                    payload = {self.parsing_keys.get("fallback_payload_key", "raw_input"): str(tool_input)}

        try:
            print(f"[Engine Tool Execution] Calling tool '{name}' [{method}] -> {base_url}")
            
            # Universal Protocol Router Execution Block
            if method == "GET":
                # GET parameters must pass strictly as URL query parameters string mappings
                response = requests.get(base_url, params=payload, headers=headers, timeout=15)
            elif method in ["POST", "PUT", "PATCH", "DELETE"]:
                # Mutation payloads must write directly to the raw socket data body wrapper stream
                response = requests.request(method, base_url, json=payload, headers=headers, timeout=15)
            else:
                return f"Execution Error: Unsupported HTTP method layout protocol variant '{method}'."

            if 200 <= response.status_code < 300:
                try:
                    return response.json()
                except ValueError:
                    return response.text if response.text else f"Success: HTTP {response.status_code}"
            return f"API Server Returned Exception (Status Code {response.status_code}): {response.text}"
        except Exception as e:
            return f"Network failure on tool '{name}': {str(e)}"

    def _query_local_ollama(self, prompt, system_prompt):
        """Layer 4: Local Model Inference Broker Connection Channel"""
        payload = {
            "model": self.model,
            "prompt": prompt,
            "system": system_prompt,
            "stream": False,
            "options": {"temperature": self.temperature},
        }
        
        if self.response_schema:
            payload["format"] = self.response_schema

        try:
            response = requests.post(self.ollama_url, json=payload, timeout=60)
            response.raise_for_status()
            return response.json().get("response", "")
        except Exception as e:
            return f"System Error: Failed linking to local Ollama server: {str(e)}"

    def parse_llm_response(self, response_text):
        """Layer 5: Config-Driven Dynamic JSON Schema Parser"""
        thought = "No documented cognitive thought process found."
        action = None
        tool_input = ""

        try:
            parsed_json = json.loads(response_text.strip())
            
            thought_k = self.parsing_keys.get("thought_key", "thought")
            action_k = self.parsing_keys.get("action_key", "action")
            input_k = self.parsing_keys.get("input_key", "input")

            thought = parsed_json.get(thought_k, thought)
            action = parsed_json.get(action_k, None)
            tool_input = parsed_json.get(input_k, "")
        except Exception as e:
            print(f"[Engine Parser Exception]: Failed parsing response array payload elements: {str(e)}")

        return thought, action, tool_input

    def run(self):
        """Layer 6: Continuous Adaptive ReAct Framework Orchestrator Loop"""
        biz_context = self.config.get("business_context", {})
        objective = biz_context.get("objective")
        success_criteria = biz_context.get("success_criteria")

        print(f"\n[*] INITIALIZING UNIVERSAL ENGINE PARSER")
        print(f"[*] Target Local Model : {self.model}")
        print(f"[*] Operational Goal   : {objective}\n")
        
        system_prompt = self.config.get("prompts", {}).get("system_instruction").format(objective=objective)

        for step in range(1, self.max_steps + 1):
            print(f"--- [Iteration Loop Step {step}/{self.max_steps}] ---")
            
            history_list = []
            for idx, h in enumerate(self.history):
                history_list.append({
                    "step": idx + 1,
                    "thought_process": h['thought'],
                    "executed_tool": h['action'],
                    "arguments_sent": h['input'],
                    "resulting_observation": h['observation']
                })
            
            history_str = json.dumps(history_list, indent=2) if history_list else "No past telemetry available. Systems clear."

            runtime_prompt = self.config.get("prompts", {}).get("agent_loop_template").format(
                objective=objective,
                success_criteria=success_criteria,
                tools_available=self._get_tools_string(),
                execution_history=history_str
            )

            llm_output = self._query_local_ollama(runtime_prompt, system_prompt)
            thought, action, tool_input = self.parse_llm_response(llm_output)

            print(f"[Thought Process]: {thought}")
            print(f"[Selected Action]: {action}")
            print(f"[Tool Arguments ]: {json.dumps(tool_input) if isinstance(tool_input, (dict, list)) else tool_input}")

            if not action:
                observation = self.parsing_keys.get("format_error_feedback", "Formatting failure.")
                action = "PARSING_EXCEPTION"
                print(f"[!] Error: Local model did not follow the required schema layout instructions.")
            else:
                observation = self._execute_dynamic_tool(action, tool_input)

            print(f"[System Observation Result]: {observation}\n")
            self.history.append({"thought": thought, "action": action, "input": tool_input, "observation": observation})

            if self.goal_achieved:
                print(f"[+] COGNITIVE TARGET REACHED SUCCESSFUL TERMINATION\nFinal Structural Artifact:\n{self.final_result}\n")
                return self.final_result
                
        print("[!] Maximum loop engine steps reached without objective closure.")
        return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Universal Autonomous ReAct Execution Engine")
    parser.add_argument("--config", type=str, required=True, help="Path targeting profile yaml maps.")
    args = parser.parse_args()
    UniversalAgentEngine(config_path=args.config).run()
