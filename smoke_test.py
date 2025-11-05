import subprocess

def run_smoke_test():
    try:
        result = subprocess.run(
            ["python3", "app.py", "add", "2", "3"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if "✅ Result: 5.0" in result.stdout:
            print("Smoke Test Passed ✅")
            return 0
        else:
            print("Smoke Test Failed ❌")
            print(result.stdout)
            return 1
    except Exception as e:
        print(f"Smoke Test Error: {e}")
        return 1

if __name__ == "__main__":
    exit(run_smoke_test())
