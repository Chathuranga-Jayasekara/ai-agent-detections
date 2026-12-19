SELECT DISTINCT a.ai_org, a.ai_actor, a.ai_run, a.ai_event_id AS first_id,
       b.ai_event_id AS second_id, b.ai_ts - a.ai_ts AS elapsed_seconds
FROM ai_events a JOIN ai_events b
  ON a.ai_org = b.ai_org AND a.ai_actor = b.ai_actor AND a.ai_run = b.ai_run
WHERE a.ai_schema = 'ai1' AND a.ai_action = 'read_file' AND a.ai_result = 'success' AND a.ai_object = 'assistant_store' AND a.ai_trust = 'unapproved' AND a.ai_class = 'credential'
  AND b.ai_schema = 'ai1' AND b.ai_action = 'open_tunnel' AND b.ai_result = 'success' AND b.ai_origin = 'assistant' AND b.ai_trust = 'unapproved'
  AND a.ai_org <> '' AND a.ai_run <> '' AND a.ai_actor <> ''
  AND a.ai_event_id <> '' AND b.ai_event_id <> '' AND a.ai_event_id <> b.ai_event_id
  AND b.ai_ts > a.ai_ts AND b.ai_ts <= a.ai_ts + 300;
