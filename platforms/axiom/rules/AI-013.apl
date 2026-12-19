['ai-events']
| where ai_schema == 'ai1' and ai_action == 'network_connect' and ai_result == 'success' and ai_origin == 'tool' and ai_boundary == 'metadata' and ai_trust == 'unapproved'
