#!/usr/bin/env bash
set -e

BASE="http://localhost:8000"

echo "=== Health Check ==="
curl -s "$BASE/health" | jq .

echo ""
echo "=== List Campaigns ==="
curl -s "$BASE/campaigns" | jq .

echo ""
echo "=== Get Campaign 1 ==="
curl -s "$BASE/campaigns/1" | jq .

echo ""
echo "=== List Creative Assets ==="
curl -s "$BASE/creative-assets" | jq .

echo ""
echo "=== List Conversion Events for Campaign 1 ==="
curl -s "$BASE/conversion-events?campaign_id=1" | jq .

echo ""
echo "=== Import Conversion Events ==="
curl -s -X POST "$BASE/conversion-events/import" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "campaign_id": 1,
        "order_id": "ORD20240615010",
        "event_type": "purchase",
        "event_time": "2024-06-15T12:00:00",
        "click_time": "2024-06-15T10:00:00",
        "value": 399.0,
        "currency": "CNY",
        "attribution_window_hours": 24
      }
    ]
  }' | jq .

echo ""
echo "=== List Attribution Windows ==="
curl -s "$BASE/attribution-windows" | jq .

echo ""
echo "=== List Anomaly Rules ==="
curl -s "$BASE/anomaly-rules" | jq .

echo ""
echo "=== Duplicate Analysis for Campaign 1 ==="
curl -s "$BASE/analysis/duplicates?campaign_id=1" | jq .

echo ""
echo "=== Attribution Health for Campaign 1 ==="
curl -s "$BASE/analysis/attribution-health?campaign_id=1" | jq .

echo ""
echo "=== Campaign Report for Campaign 1 ==="
curl -s "$BASE/reports/campaign/1" | jq .

echo ""
echo "=== Generate Report for Campaign 1 ==="
curl -s -X POST "$BASE/reports/campaign/1/generate" | jq .

echo ""
echo "Done."
