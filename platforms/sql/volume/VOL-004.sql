SELECT ai_org, ai_actor, ai_source, ai_ts - (ai_ts % 60) AS window_s,
       COUNT(DISTINCT ai_event_id) AS hits
FROM ai_events
WHERE ai_schema = 'ai1' AND ai_action = 'delegate' AND ai_result = 'success' AND ai_origin = 'agent'
  AND ai_org <> '' AND ai_actor <> '' AND ai_source <> '' AND ai_event_id <> ''
GROUP BY ai_org, ai_actor, ai_source, ai_ts - (ai_ts % 60)
HAVING COUNT(DISTINCT ai_event_id) >= 40;
