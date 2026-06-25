Parse the Apache CLF access log at `/app/access.log` and write a JSON report to `/app/report.json`.

The report must be a JSON object with exactly three keys:

1. `total_requests` — integer, the total number of log lines (excluding blank lines).
2. `unique_ips` — integer, the count of distinct client IP addresses.
3. `top_path` — string, the request path that appears most frequently (e.g. `"/index.html"`).

Do not modify `/app/access.log`.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
