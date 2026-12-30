
import pythonEnvironment

# This file was coded (mostly) with AI
import random
import json
from collections import Counter
from datasets import load_dataset

# Configuration
DATASET = "HuggingFaceFW/fineweb"
SAMPLE_SIZE = 100_000
SEED = 42
OUTPUT_FILE = "url_character_distribution.json"

def main():
    rng = random.Random(SEED)

    # Stream records directly from Hugging Face
    dataset = load_dataset(
        DATASET,
        split="train",
        streaming=True,
    )

    sample = []
    seen = 0

    print("Streaming URLs...")

    for record in dataset:
        url = record.get("url")

        if not isinstance(url, str) or not url:
            continue

        seen += 1

        # Reservoir sampling
        if len(sample) < SAMPLE_SIZE:
            sample.append(url)
        else:
            i = rng.randrange(seen)
            if i < SAMPLE_SIZE:
                sample[i] = url

        if seen % 100_000 == 0:
            print(url)
            print(f"Seen: {seen:,}")

        # Stop early if you want a bounded streaming pass.
        # Remove this condition to sample the entire stream.
        if seen >= 1_000_000:
            break

    print(f"\nURLs processed: {seen:,}")
    print(f"URLs sampled: {len(sample):,}")

    # Calculate character distribution
    counts = Counter()

    for url in sample:
        counts.update(url)

    total = sum(counts.values())

    print(f"Total characters: {total:,}\n")

    for char, count in counts.most_common():
        print(
            f"{repr(char):12} "
            f"{count / total:8.4f}%"
        )

    # Export results
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        json.dump({char:count/total for char,count in counts.most_common()}|{"EOS":SAMPLE_SIZE/total},f)

    print(f"\nSaved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
