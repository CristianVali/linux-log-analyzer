# Runbook: Disk full

**Symptom:** Errors like "No space left on device", application cannot write logs or files, service crashes.

## 1. Confirm
```
df -h              # which filesystem is full?
df -i              # out of inodes? (many tiny files)
```

## 2. Find what uses the space
```
du -xh /var --max-depth=1 2>/dev/null | sort -h | tail -10
find /var/log -type f -size +100M
```
Replace `/var` with the full filesystem found in step 1.

## 3. Check for deleted files still held open
Sometimes you delete a big file but the space is not freed, because a process still has it open.
```
lsof +L1
```
Restart the process listed there to release the space.

## 4. Free space safely
- Compress or remove old rotated logs (`*.gz`, `*.1`), not the live log file.
- Clean the journal: `journalctl --vacuum-size=200M`
- If a live log must be emptied, truncate it instead of deleting it: `: > /var/log/app/app.log`

## 5. Verify
```
df -h
systemctl status <service>
```
Confirm the service runs and writes normally.

## 6. Prevent
- Configure `logrotate` for the application logs.
- Add a monitoring alert when disk usage passes 80%.
