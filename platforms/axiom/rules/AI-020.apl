['ai-events']
| where ai_schema == 'ai1' and ai_action == 'authorize' and ai_result == 'success' and ai_binding == 'mismatch' and ai_object == 'audience' and ai_protocol == 'delegated'
