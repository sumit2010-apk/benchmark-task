Analyze the `access.log` file in the working directory and generate a JSON report.

Requirements:

1. Create a file named `/app/out.json`.
2. The file must contain valid JSON.
3. The JSON object must contain the following fields:
   - `total_requests` (integer): the total number of requests in the log.
   - `unique_ips` (integer): the number of unique client IP addresses in the log.
   - `top_path` (string): the most frequently requested request path.

No additional output is required.