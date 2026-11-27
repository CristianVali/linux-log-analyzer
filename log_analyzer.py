# Simple log analyzer
# Reads a log file and counts how many lines are INFO, WARN and ERROR.
# Then it prints all the error lines.

filename = "sample.log"

info_count = 0
warn_count = 0
error_count = 0
error_lines = []

file = open(filename)

for line in file:
    if "ERROR" in line or "CRITICAL" in line:
        error_count = error_count + 1
        error_lines.append(line.strip())
    elif "WARN" in line:
        warn_count = warn_count + 1
    elif "INFO" in line:
        info_count = info_count + 1

file.close()

print("LOG SUMMARY")
print("-----------")
print("INFO  :", info_count)
print("WARN  :", warn_count)
print("ERROR :", error_count)

print()
print("Error lines:")
for line in error_lines:
    print(line)
