import subprocess
import tempfile
from pathlib import Path


def evaluate_cpp(source_code, test_cases):
    """Compile and run trusted local C++ submissions against test cases.

    This is intended for local learning only. It is not a secure sandbox
    for executing code submitted by untrusted users on a public server.
    """
    with tempfile.TemporaryDirectory() as temp_dir:
        folder = Path(temp_dir)
        source_file = folder / "solution.cpp"
        executable = folder / ("solution.exe" if __import__("os").name == "nt" else "solution")
        source_file.write_text(source_code, encoding="utf-8")
        try:
            compilation = subprocess.run(
                ["g++", "-std=c++17", str(source_file), "-o", str(executable)],
                capture_output=True, text=True, timeout=15
            )
        except FileNotFoundError:
            return {"status": "Compiler not found", "message": "G++ was not found. Install a C++ compiler and add it to PATH.", "results": []}
        except subprocess.TimeoutExpired:
            return {"status": "Compilation timeout", "message": "Compilation took too long.", "results": []}
        if compilation.returncode != 0:
            return {"status": "Compilation Error", "message": compilation.stderr or "Compilation failed.", "results": []}

        results = []
        for test in test_cases:
            try:
                execution = subprocess.run(
                    [str(executable)], input=test["input"], capture_output=True,
                    text=True, timeout=2
                )
                if execution.returncode != 0:
                    results.append({"status": "Runtime Error", "expected_output": test["expected"], "actual_output": execution.stderr or f"Exit code: {execution.returncode}", "error": execution.stderr})
                else:
                    actual = execution.stdout.strip()
                    expected = str(test["expected"]).strip()
                    results.append({"status": "Passed" if actual == expected else "Wrong Answer", "expected_output": expected, "actual_output": actual})
            except subprocess.TimeoutExpired:
                results.append({"status": "Time Limit Exceeded", "expected_output": test["expected"], "actual_output": "Program exceeded the 2-second limit."})
        return {"status": "Compiled Successfully", "message": "Compilation completed.", "results": results}
