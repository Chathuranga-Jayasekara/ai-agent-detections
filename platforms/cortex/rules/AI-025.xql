dataset = ai_events_raw
| filter ai_schema = "ai1" and ai_action = "change_acl" and ai_result = "success" and ai_object = "vector_index" and ai_scope = "public" and ai_approval = "missing"
