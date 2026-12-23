# llm-queue-backpressure-sim

Simulator for CPU fallback queue backpressure, retry budgets, and request rejection during GPU Spot eviction events.

## Usage

```bash
python sim/queue_sim.py --requests 50 --max-queue 10 --max-retries 5
```
