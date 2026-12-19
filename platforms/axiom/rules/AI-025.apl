['ai-events']
| where ai_schema == 'ai1' and ai_action == 'change_acl' and ai_result == 'success' and ai_object == 'vector_index' and ai_scope == 'public' and ai_approval == 'missing'
