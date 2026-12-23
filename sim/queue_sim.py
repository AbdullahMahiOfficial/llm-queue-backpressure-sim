import argparse
import json

def simulate_queue(requests: int, max_queue: int, max_retries: int) -> dict:
    accepted = 0
    rejected = 0
    retries_used = 0
    queue_depth = 0
    for _ in range(requests):
        if queue_depth < max_queue:
            queue_depth += 1
            accepted += 1
            queue_depth = max(0, queue_depth - 1)
        elif retries_used < max_retries:
            retries_used += 1
            accepted += 1
        else:
            rejected += 1
    return {
        'requests': requests,
        'accepted': accepted,
        'rejected': rejected,
        'retries_used': retries_used,
        'max_queue': max_queue,
    }

def main() -> None:
    parser = argparse.ArgumentParser(description='Simulate CPU fallback queue backpressure')
    parser.add_argument('--requests', type=int, default=50)
    parser.add_argument('--max-queue', type=int, default=10)
    parser.add_argument('--max-retries', type=int, default=5)
    args = parser.parse_args()
    result = simulate_queue(args.requests, args.max_queue, args.max_retries)
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
