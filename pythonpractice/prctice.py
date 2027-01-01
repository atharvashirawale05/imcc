import subprocess

commands = [
    ["git", "add", "."],
    ["git", "commit", "-m", "Update backend and test APIs"],
    ["git", "push", "origin", "atharva"]
]

for command in commands:
    result = subprocess.run(command, capture_output=True, text=True)

    print(result.stdout)
    print(result.stderr)

    if result.returncode != 0:
        print("Command failed:", " ".join(command))
        break

print("Git push process completed!")