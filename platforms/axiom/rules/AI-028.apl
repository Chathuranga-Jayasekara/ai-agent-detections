['ai-events']
| where ai_schema == 'ai1' and ai_action == 'execute_hook' and ai_result == 'success' and ai_trust == 'unapproved' and ai_origin == 'workspace'
