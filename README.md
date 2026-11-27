# Linux Log Analyzer

A very small Python script that reads a log file, counts how many lines are INFO, WARN and ERROR, and prints all the error lines. It also includes troubleshooting runbooks for common Linux production incidents.

## What is inside

```
linux-log-analyzer/
├── log_analyzer.py      # the script
├── sample.log           # fictional example log (no real data)
└── runbooks/
    ├── disk-full.md
    ├── service-down.md
    └── high-cpu.md
```

## How to run

You need Python 3 (no extra packages). In the project folder:

```
python log_analyzer.py
```

The script reads `sample.log`. To analyze another file, change the name on the line `filename = "sample.log"` at the top of the script.

## Example output

```
LOG SUMMARY
-----------
INFO  : 13
WARN  : 7
ERROR : 13

Error lines:
2026-11-27 09:03:22 web01 app[1204]: ERROR Database connection timeout after 30s
2026-11-27 09:03:52 web01 app[1204]: ERROR Database connection timeout after 30s
2026-11-27 09:05:01 web01 app[1204]: ERROR Database connection timeout after 45s
2026-11-27 09:06:10 db01 postgres[2210]: ERROR Connection refused: max_connections reached
2026-11-27 09:06:45 db01 postgres[2210]: ERROR Connection refused: max_connections reached
2026-11-27 10:15:32 web01 app[1204]: ERROR Disk write failed: No space left on device
2026-11-27 10:15:40 web01 app[1204]: ERROR Disk write failed: No space left on device
2026-11-27 10:15:55 web01 app[1204]: CRITICAL Cannot write log file /var/log/app/app.log
2026-11-27 10:16:20 web01 systemd[1]: ERROR app.service: Main process exited, code=exited, status=1
2026-11-27 10:16:35 web01 app[1388]: ERROR Disk write failed: No space left on device
2026-11-27 12:45:33 web01 app[1502]: ERROR Upstream payment-api returned status 503
2026-11-27 12:45:48 web01 app[1502]: ERROR Upstream payment-api returned status 503
2026-11-27 12:46:02 web01 app[1502]: ERROR Upstream payment-api returned status 502
```

## How it works

1. Opens the log file and reads it line by line.
2. If the line contains ERROR or CRITICAL, it counts it as an error and keeps the line.
3. Otherwise it counts WARN and INFO lines.
4. Prints the totals and then the list of error lines.

## Runbooks

Step-by-step procedures with symptom, checks, fix and prevention:

- [Disk full](runbooks/disk-full.md)
- [Service not responding](runbooks/service-down.md)
- [High CPU / slow server](runbooks/high-cpu.md)

`sample.log` is fictional and contains an example incident (database connections, disk full, upstream errors), so the script and the runbooks can be tried together.
