# Test run notes

Full suite (`python3 -m pytest tests`) run three times, with `sleep 240` between runs,
after fixing #3829, #3296 and #2716.

| Run | Passed | Skipped | xfailed | Wall time |
|-----|--------|---------|---------|-----------|
| 1   | 622    | 15      | 1       | 77.66s    |
| 2   | 622    | 15      | 1       | 79.91s    |
| 3   | 622    | 15      | 1       | 78.29s    |

Results were identical across runs; no flakiness observed.
