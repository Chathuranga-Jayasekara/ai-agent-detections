SELECT ai_org, ai_actor, ai_source, ai_ts - (ai_ts % 300) AS window_s,
       COUNT(DISTINCT ai_event_id) AS hits
FROM ai_events
WHERE ai_schema = 'ai1' AND ai_action = 'retrieve' AND ai_result = 'success' AND ai_class = 'restricted'
  AND ai_org <> '' AND ai_actor <> '' AND ai_source <> '' AND ai_event_id <> ''
GROUP BY ai_org, ai_actor, ai_source, ai_ts - (ai_ts % 300)
HAVING COUNT(DISTINCT ai_event_id) >= 80;
