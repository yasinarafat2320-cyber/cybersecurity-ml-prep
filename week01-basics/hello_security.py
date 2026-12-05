student_name = "Md. Yasin Arafat"
target_field = "Cybersecurity & ML Security"

print(f"Developer: {student_name}")
print(f"Research Track: {target_field}")

passwords = ["12345", "dhaka2026", "Yarr@Studio#2026"]

for pwd in passwords:
    if len(pwd) >= 12:
        print(f"[STRONG] {pwd}")
    else:
        print(f"[WEAK]   {pwd} (only {len(pwd)} characters)")
