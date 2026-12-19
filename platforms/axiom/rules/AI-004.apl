['ai-events']
| where ai_schema == 'ai1' and ai_action == 'build_context' and ai_result == 'success' and ai_signal == 'injection' and ai_origin == 'tool' and ai_role == 'instruction'
