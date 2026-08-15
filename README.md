# Data Structure Optimization for HPC, Linked List vs. Array (Python)

**Author:** Bilal Khalid

**Course:** MSCS-532-B01: Algorithms & Data Structures

**Assignment:** Optimization Technique and Implementation Project Report

## Overview

This project demonstrates a data structure optimization technique inspired by Azad, Iqbal, Hassan, and Roy (2023). It compares a hand-built **linked list** with Python's built-in **list** to examine the impact of memory and cache locality on performance.

Both structures use the same random data and are tested by summing **10,000, 100,000, and 500,000 elements**. Each test uses the best of five runs.

## Requirements

* Python 3.7+
* Standard library only (`time`, `random`)
* No external packages required

## How to Run

```bash
git clone https://github.com/BilalKhalid46077/MSCS-532-Final-Project
download the .py file and run:
python data_structure_optimization.py
```

The program builds both data structures, runs the performance tests, and displays a results table showing execution time and speedup.

## Purpose

The goal is to demonstrate how choosing a more memory-efficient data structure can improve performance, particularly as the dataset size increases.

## Reference

Azad, S., Iqbal, M., Hassan, M., & Roy, A. (2023). *An empirical study of high performance computing (HPC) performance bugs*.
