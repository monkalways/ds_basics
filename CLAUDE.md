# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Structure

This is a data structures learning repository focused on fundamental algorithms and LeetCode problems. The codebase is organized into topic-based directories:

### Core Structure
- `binary_tree/` - Binary tree algorithms and utilities
  - `mono.py` - Monotonic subtree counting implementation with TreeNode utilities
  - `leetcode.ipynb` - Tree traversal patterns reference and examples
- `heap/` - Heap data structures and related algorithms
  - `heapq.ipynb` - Python heapq library examples and custom heap implementations
  - `leetcode/` - Heap-based LeetCode solutions (problems 215, 347, 373)
  - `s3/` - Advanced heap implementations
    - `s3_heap/` - Custom heap with lazy deletion pattern
    - `s3_avl/` - AVL tree implementation
- `venv/` - Python virtual environment (should be ignored for development)

## Development Environment

This project uses Python with a virtual environment setup. The codebase includes:

### Key Components
1. **TreeNode Utilities** (`binary_tree/mono.py`): Standard binary tree node definition and array-to-tree conversion utilities
2. **Heap with Lazy Deletion** (`heap/s3/s3_heap/heap_with_lazy_deletion.py`): Advanced heap implementation supporting efficient deletion operations using tombstone pattern
3. **Jupyter Notebooks**: Interactive examples and reference materials for learning

### Running Code
- Python files can be executed directly: `python binary_tree/mono.py`
- Jupyter notebooks require: `jupyter notebook` or similar environment
- Individual LeetCode solutions are standalone Python files

### Code Patterns
- **TreeNode**: Standard binary tree node with `val`, `left`, `right` attributes
- **Heap Operations**: Uses Python's `heapq` module for basic operations, custom implementations for advanced features
- **LeetCode Style**: Functions typically follow LeetCode class/method structure with type hints

### Testing
No formal testing framework is configured. Code validation is done through:
- Direct execution of Python files with embedded test cases
- Jupyter notebook cell execution for interactive testing
- Manual verification against LeetCode expected outputs