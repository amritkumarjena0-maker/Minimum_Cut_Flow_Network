# Minimum Cut in a Flow Network

## Description
A Python implementation of the Minimum Cut problem in a flow network using the Ford-Fulkerson method with Edmonds-Karp BFS.

## Features
- Flow network representation using an adjacency matrix.
- Breadth-First Search (BFS).
- Maximum flow calculation.
- Minimum cut edge identification.
- Minimum cut capacity calculation.
- Residual graph management.

## Technologies
- Python 3
- Collections module
- Queue (deque)
- Graph Algorithms

## Requirements
- Python 3.x

## How to Run
```bash
python minimum_cut.py
```

## Algorithm
Ford-Fulkerson Algorithm with Edmonds-Karp BFS.

## Complexity
- Time Complexity: O(VE²)
- Space Complexity: O(V²)

## Output
Maximum Flow: 23

Minimum Cut Capacity: 23

## Result
The program successfully calculates the maximum flow and identifies the minimum cut edges in a flow network.
