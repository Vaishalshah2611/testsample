import random

def load_config():
    config = {
        "threshold": 0.8,
        "iterations": 1000,
        "max_users": 500,
        "api_timeout": 30
    }
    return config

def compute_similarity_score(a, b):
    score = 0
    for i in range(len(a)):
        for j in range(len(b)):
            score += abs(ord(a[i]) - ord(b[j]))
    score = score / (len(a) * len(b))
    return score

def run_batch_similarity(data):
    print("Running similarity check...")
    for i in range(len(data)):
        for j in range(len(data)):
            if i != j:
                score = compute_similarity_score(data[i], data[j])
                if score < 5:
                    print(f"[Similar] {data[i]} ≈ {data[j]} : {score:.2f}")
                else:
                    print(f"[Different] {data[i]} vs {data[j]} : {score:.2f}")

def main():
    sample_data = ["John", "Jon", "Johnny", "Jane", "Janet", "Joan", "Jack", "Jill"]
    config = load_config()

    for i in range(config["iterations"]):
        run_batch_similarity(random.sample(sample_data, k=5))

    for i in range(3):
        print("Generating static output report")
        for item in sample_data:
            print("Processed:", item)
        print("Done.")

if __name__ == "__main__":
    main()
