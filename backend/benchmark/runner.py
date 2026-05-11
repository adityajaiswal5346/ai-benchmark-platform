import time
import json
import psutil
import threading

from models.router import get_model_name
from models.model_client import generate_text


# 🔹 RAM usage
def get_ram_usage():
    return round(psutil.virtual_memory().used / (1024 ** 3), 2)


# 🔹 Concurrent test (throughput)
def run_concurrent_test(model_key, prompt, users=5):
    threads = []

    def task():
        generate_text(get_model_name(model_key), prompt)

    start = time.time()

    for _ in range(users):
        t = threading.Thread(target=task)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    end = time.time()

    return round(end - start, 2)


# 🔹 Single test (multi-run)
def run_single_test(model_key, prompt, runs=3):
    latencies = []
    tps_list = []

    for _ in range(runs):
        start = time.time()

        response, tps = generate_text(get_model_name(model_key), prompt)

        end = time.time()

        latencies.append(end - start)
        tps_list.append(tps)

    avg_latency = round(sum(latencies) / len(latencies), 2)
    avg_tps = round(sum(tps_list) / len(tps_list), 2)

    return {
        "model": model_key,
        "prompt": prompt,
        "avg_latency": avg_latency,
        "tokens_per_sec": avg_tps,
        "ram_used": get_ram_usage()
    }


# 🔹 Benchmark runner
def run_benchmark():
    prompts = [
        "Explain machine learning",
        "What is artificial intelligence?",
        "Explain deep learning simply"
    ]

    models = ["small", "medium", "phi"]

    results = []

    for model in models:
        print(f"\nRunning tests for model: {model}")

        for prompt in prompts:
            result = run_single_test(model, prompt)

            # 🔥 Throughput test
            throughput_time = run_concurrent_test(model, prompt, users=5)
            result["throughput_time_5_users"] = throughput_time

            results.append(result)

            print(f"Prompt: {prompt}")
            print(f"Avg Latency: {result['avg_latency']} sec")
            print(f"Tokens/sec: {result['tokens_per_sec']}")
            print(f"Throughput (5 users): {throughput_time} sec")
            print(f"RAM Used: {result['ram_used']} GB\n")

    return results


# 🔹 Main execution
if __name__ == "__main__":
    data = run_benchmark()

    # Save results
    with open("reports/results.json", "w") as f:
        json.dump(data, f, indent=4)

    print("\n✅ Results saved in reports/results.json")