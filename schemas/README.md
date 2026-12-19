# Values referenced in rules

These are the values that can produce matches. Record legitimate and unknown outcomes too. See the [semantics](../docs/telemetry.md) and [schema](event.schema.json).

| Field | Values |
| --- | --- |
| ai_action | accept_task, add_credential, approve, authorize, build_context, change_acl, database_write, delegate, delete_guardrail, delete_logging, deploy_model, disable_control, execute_hook, execute_process, export_model, file_seen, grant_role, index_document, inspect_input, install_package, invoke_model, invoke_tool, load_model, load_skill, memory_write, model_admin, network_connect, open_tunnel, provider_finding, publish_decision, read_file, register_tool, retrieve, route_model, send_mail, send_output, start_training, transfer |
| ai_approval | denied, granted, missing |
| ai_binding | mismatch, replayed |
| ai_boundary | cross_tenant, external, metadata |
| ai_class | credential, restricted |
| ai_environment | production |
| ai_impact | high |
| ai_lifecycle | suspended |
| ai_limit | budget_exceeded, depth_exceeded, rate_exceeded |
| ai_object | agent_identity, agent_monitor, assistant_store, audience, bedrock, dataset, description, guardduty, input_schema, model, ollama, peer_identity, signature, skill, vector_index, weights |
| ai_origin | agent, assistant, document, external, model, peer, tool, user, workspace |
| ai_protocol | delegated, mcp |
| ai_result | observed, success |
| ai_role | instruction |
| ai_schema | ai1 |
| ai_scope | expanded, outside, public, self |
| ai_signal | cost_anomaly, direct_injection, injection, invocation_anomaly, listed_package, listed_sha256, prompt_canary |
| ai_trust | unapproved |
| ai_validation | failed, skipped |
