# Runbook: Service not responding

**Symptom:** Users report errors, the health check fails, or the service is not reachable.

## 1. Is the service running?
```
systemctl status <service>
```
Note the state (active / failed) and the last log lines shown.

## 2. Read the logs
```
journalctl -u <service> -n 100 --no-pager
```
Look for the first error after the last successful start, not only the last line.

## 3. Is it listening on the expected port?
```
ss -tlnp | grep <port>
```
If nothing is listening, the process is down or crashed on startup.

## 4. Check the usual causes
- Disk full: `df -h`
- Out of memory: `free -m` and `dmesg | grep -i "out of memory"`
- Configuration or dependency problem: check recent changes and the application config.
- A dependency is down (database, upstream API): test the connection from the server.

## 5. Restart and verify
```
systemctl restart <service>
systemctl status <service>
curl -i http://localhost:<port>/health
```

## 6. After recovery
- Write down the cause and the fix.
- If it was a recent change, consider rolling it back.
- Add monitoring so the next failure is detected before the users report it.
