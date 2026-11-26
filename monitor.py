import os
import platform

print("=== System Security & Health Check ===")
print(f"OS: {platform.system()} {platform.release()}")
print(f"Hostname: {platform.node()}")
print("\n--- Current Logged-in Users ---")
os.system("who")
