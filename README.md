# Design and Analysis of Algorithms Homework 05

This project contains Python implementations for two homework tasks.

## Tasks

Task 1 will implement a `BloomFilter` class and a
`check_password_uniqueness` function for checking password uniqueness while
handling invalid and empty password values correctly.

Task 2 will compare exact unique IP counting with HyperLogLog. It will read
`lms-stage-access.log` line by line from the project root. The log file must
contain JSON lines, and IP addresses must be stored in the `remote_addr` field.

## Requirements

- Python 3.11+

Install dependencies:

```bash
pip install -r requirements.txt
```

## Log File

Place `lms-stage-access.log` in the project root before running Task 2.

## Run

```bash
python3 task1.py
python3 task2.py
```
