# Runbook: High CPU / slow server

**Symptom:** Slow responses, timeouts, monitoring alert for CPU or load.

## 1. Check the load
```
uptime
```
Three numbers: load over 1, 5 and 15 minutes. Compare them with the number of CPU cores (`nproc`). A load much higher than the core count means the server is overloaded.

## 2. Find the heavy processes
```
top                              # press q to quit
ps aux --sort=-%cpu | head -10
```

## 3. Is it really CPU, or waiting on disk?
```
vmstat 1 5
```
- High `us` / `sy` columns: the CPU is busy computing.
- High `wa` column: processes wait for disk. Check disk space and disk activity instead.

## 4. Understand why
- Check the process logs: `journalctl -u <service> -n 100 --no-pager`
- Did traffic increase? Did a new release go out? Is a batch job or backup running?
- Is the same process restarting in a loop?

## 5. Act
- Runaway or stuck process: restart the service.
- Legitimate heavy job: wait, reschedule, or limit it.
- Not enough capacity: escalate for scaling (more CPU or more instances).

## 6. Verify and prevent
Confirm load drops (`uptime`) and users are no longer affected. Add an alert on CPU and load so the problem is seen earlier.
