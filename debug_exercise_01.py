attempts = ["failed", "failed", "success", "failed"]
failed_count = 0
for attempt in attempts:
    if attempt == "failed":
        failed_count += 1
if failed_count >= 3:
     print("Account locked")
else:
    print("Account active")