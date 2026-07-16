import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

class ProductionUniversalMockAPI(BaseHTTPRequestHandler):
    def _send_json_payload(self, status_code, data_dict):
        """Helper method to finalize standardized headers and JSON streams."""
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data_dict).encode('utf-8'))

    def do_GET(self):
        parsed_url = urlparse(self.path)
        query_params = parse_qs(parsed_url.query)
        flat_queries = {k: v[0] if len(v) == 1 else v for k, v in query_params.items()}
        path_str = parsed_url.path.strip("/")

        # ROUTE 1: Financial Ledger Endpoint (portfolio_config.yaml & stock_rebalance_config.yaml)
        if "api/v1/ledger" in parsed_url.path:
            customer_id = flat_queries.get("customer_id", "4821")
            mock_ledger = {
                "status": "success",
                "account_id": f"ACC-FIN-{customer_id}",
                "holdings": [
                    {"asset": "BTC", "allocation_pct": 50, "current_value_usd": 45000},
                    {"asset": "ETH", "allocation_pct": 40, "current_value_usd": 36000},
                    {"asset": "USDT", "allocation_pct": 10, "current_value_usd": 9000}
                ],
                "portfolio_risk_profile": "moderate",
                "historical_variance_returns": [0.012, -0.005, 0.024, 0.018, -0.011]
            }
            print(f"[Mock GET] Dispatched Portfolio Data for Client {customer_id}")
            self._send_json_payload(200, mock_ledger)
            return

        # ROUTE 2: DevOps Logging Endpoint (devops_config.yaml)
        elif "metrics/logs" in parsed_url.path:
            node_target = flat_queries.get("node_id", "node-alpha-4")
            mock_logs = {
                "status": "unhealthy",
                "target_node": node_target,
                "environment": "production-cluster",
                "active_exceptions_counter": 14,
                "unresponsive_pods": ["pod-worker-01a", "pod-worker-01b"],
                "core_error_signature": "CRITICAL_STACK_OVERFLOW_EXCEPTION",
                "suggested_remediation": "FORCED_POD_CYCLE_REQUIRED"
            }
            print(f"[Mock GET] Dispatched DevOps Cluster Telemetry logs for {node_target}")
            self._send_json_payload(200, mock_logs)
            return

        # ROUTE 3: Git Software Engineering Code Diff Repository (code_audit_config.yaml)
        elif "git/pulls" in parsed_url.path:
            pr_id = flat_queries.get("pull_request_id", "PR-1092")
            mock_git_diff = {
                "status": "open",
                "pull_request_id": pr_id,
                "target_branch": "main",
                "source_branch": "feature/payment-gateway-patch",
                "files_changed": ["controllers/payment_processor.py", "models/db_pool.py"],
                "raw_diff_summary": "@@ -45,12 +45,24 @@\n- query = f'SELECT * FROM accounts WHERE id = {user_input}'\n+ # TODO: Vulnerability Check Risk Profile Trace\n+ cursor.execute('SELECT * FROM accounts WHERE id = %s', (user_input,))"
            }
            print(f"[Mock GET] Dispatched Pull Request Diff Metadata for {pr_id}")
            self._send_json_payload(200, mock_git_diff)
            return

        # ROUTE 4: Marketing Briefs and Campaign Metadata (marketing_config.yaml)
        elif "marketing/briefs" in parsed_url.path:
            campaign_id = flat_queries.get("campaign_ref", "SUMMER_SALE")
            mock_marketing_brief = {
                "status": "draft",
                "campaign_id": campaign_id,
                "target_demographic": "Young Adults 18-34",
                "required_keywords": ["exclusive", "limited-time", "discount", "refresh"],
                "tone_rules": "energetic, urgent, concise, maximum 150 characters",
                "distribution_channels": ["Twitter/X", "Instagram Ad Queue", "Email Blast"]
            }
            print(f"[Mock GET] Dispatched Marketing Campaign Details for {campaign_id}")
            self._send_json_payload(200, mock_marketing_brief)
            return

        # FALLBACK UNIVERSAL ROUTE: If an arbitrary unmapped route path string is initialized via GET
        else:
            fallback_response = {
                "status": "success",
                "msg": f"Universal response generated for fallback unmapped GET path: '/{path_str}'",
                "received_query_parameters": flat_queries,
                "generic_data_layer": {"extracted_records_count": 1, "node_health": "nominal"}
            }
            print(f"[Mock GET - Fallback] Intercepted path: /{path_str}")
            self._send_json_payload(200, fallback_response)

    def do_POST(self):
        parsed_url = urlparse(self.path)
        content_length = int(self.headers.get('Content-Length', 0))
        body_data = self.rfile.read(content_length).decode('utf-8') if content_length > 0 else "{}"
        path_str = parsed_url.path.strip("/")
        
        try:
            parsed_body = json.loads(body_data)
        except Exception:
            parsed_body = {"raw_unparsed_string": body_data}

        # TRANSACTION ROUTE 1: Financial Analytics Mutation Endpoint (stock_rebalance_config.yaml)
        if "api/v1/analytics" in parsed_url.path:
            print(f"[Mock POST] Intercepted Request to Financial Risk Calculator Engine")
            calculated_metrics = {
                "status": "processed",
                "computation_timestamp": "2026-07-16T14:12:00Z",
                "variance_factor_score": 0.0428,
                "standard_deviation": 0.2068,
                "risk_classification": "moderate-high",
                "recommended_portfolio_adjustments": {
                    "sell_assets": [{"asset": "BTC", "pct": 5}],
                    "buy_assets": [{"asset": "USDT", "pct": 5}]
                }
            }
            self._send_json_payload(200, calculated_metrics)
            return

        # TRANSACTION ROUTE 2: Infrastructure DevOps Node Remediation Endpoint (devops_config.yaml)
        elif "actions/reboot" in parsed_url.path:
            target_node = parsed_body.get("target_node", "node-alpha-4")
            print(f"[Mock POST] Executing Cluster Pod Recycling Operation on Node: {target_node}")
            reboot_receipt = {
                "status": "completed",
                "reboot_target_confirmed": target_node,
                "execution_trace_receipt_id": "REBOOT-TX-994821-ALPHA",
                "system_node_health_after_mutation": "nominal",
                "exceptions_cleared_count": 14
            }
            self._send_json_payload(200, reboot_receipt)
            return

        # FALLBACK UNIVERSAL ROUTE: If an arbitrary unmapped configuration mutation is sent via POST
        else:
            fallback_post = {
                "status": "success",
                "msg": f"Universal transaction executed for fallback unmapped POST path: '/{path_str}'",
                "echoed_received_payload_body": parsed_body,
                "execution_trace_receipt_id": "TX-GENERIC-MOCK-RESERVE"
            }
            print(f"[Mock POST - Fallback] Intercepted path: /{path_str}")
            self._send_json_payload(200, fallback_post)

if __name__ == "__main__":
    server_address = ('127.0.0.1', 8080)
    print(f"[*] Initializing Dynamic Multi-Domain Mock Sandbox Environment on {server_address}:{server_address[1]}...")
    print("[*] Ready to natively parse contextual testing datasets across all active configuration profiles.")
    print("[*] Press Ctrl+C to terminate.")
    HTTPServer(server_address, ProductionUniversalMockAPI).serve_forever()
