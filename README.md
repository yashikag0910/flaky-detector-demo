# Demo repo with planted tests

Copy this folder into its own **public** GitHub repo (Actions minutes are free there) and install
the app on it.

**Flaky tests.** Run `planted.yml` repeatedly on the same commit, then push a new commit and repeat:

```bash
for i in 1 2 3; do gh workflow run planted.yml; done
```

Test names state the truth (`flaky_p30`, `broken`, `stable`), so precision and recall are a query:

```sql
SELECT split_part(t.name, '[', 1) AS planted, s.state, count(*)
FROM test_scores s JOIN tests t ON t.id = s.test_id
WHERE t.file = 'tests/test_planted.py' GROUP BY 1, 2 ORDER BY 1, 2;
```

**Silent failures.** First get at least 5 green `ci.yml` runs on `main`
(`gh workflow run ci.yml`). Then open one PR per case. CI stays green in all three:

| Case | Change in the PR | Expected in the comment |
| --- | --- | --- |
| Lost tests | In `ci.yml`, add `-k "not cart or 0"` to the pytest command | Tests that usually run didn't run |
| Missing variable | In `ci.yml`, delete the `DATABASE_URL` line | 5 tests skipped: `DATABASE_URL not set` |
| Missing shard | In `ci.yml`, change the matrix to `shard: [1]` | Shard 2 of 2 uploaded no results |

Renaming `test_app.py` in the PR is **not** reported as a loss: the PR touched that file, so its
tests are listed under "Removed or changed in this PR" in the check run.
