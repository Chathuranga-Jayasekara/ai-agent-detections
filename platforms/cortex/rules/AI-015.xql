dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "register_tool" and ai_result = "success" and ai_protocol = "mcp" and ai_binding = "mismatch" and ai_object = "input_schema"
