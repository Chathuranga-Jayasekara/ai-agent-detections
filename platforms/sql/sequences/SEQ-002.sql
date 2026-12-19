SELECT DISTINCT a.ai_org, a.ai_actor, a.ai_run, a.ai_event_id AS first_id,
       b.ai_event_id AS second_id, b.ai_ts - a.ai_ts AS elapsed_seconds
FROM ai_events a JOIN ai_events b
  ON a.ai_org = b.ai_org AND a.ai_actor = b.ai_actor AND a.ai_run = b.ai_run
WHERE a.ai_schema = 'ai1' AND a.ai_action = 'invoke_tool' AND a.ai_result = 'success' AND a.ai_protocol = 'mcp' AND a.ai_trust = 'unapproved'
  AND b.ai_schema = 'ai1' AND b.ai_action = 'transfer' AND b.ai_result = 'success' AND b.ai_class = 'restricted' AND b.ai_boundary = 'external' AND b.ai_trust = 'unapproved' AND b.ai_origin = 'agent'
  AND a.ai_org <> '' AND a.ai_run <> '' AND a.ai_actor <> ''
  AND a.ai_event_id <> '' AND b.ai_event_id <> '' AND a.ai_event_id <> b.ai_event_id
  AND b.ai_ts > a.ai_ts AND b.ai_ts <= a.ai_ts + 600;
