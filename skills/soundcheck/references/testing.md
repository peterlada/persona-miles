# Soundcheck: tests and CI that earn their time

Read from the sources on 30 December 2026.

| Key | Source |
|---|---|
| `pyramid` | https://martinfowler.com/articles/practical-test-pyramid.html |
| `f-pyramid` | https://martinfowler.com/bliki/TestPyramid.html |
| `f-coverage` | https://martinfowler.com/bliki/TestCoverage.html |
| `f-flaky` | https://martinfowler.com/articles/nonDeterminism.html |
| `f-ci` | https://martinfowler.com/articles/continuousIntegration.html |
| `f-integration` | https://martinfowler.com/bliki/IntegrationTest.html |
| `swe/<chapter>` | `https://abseil.io/resources/swe-book/html/<chapter>.html` |
| `g-coverage` | https://testing.googleblog.com/2020/08/code-coverage-best-practices.html |
| `g-sizes` | https://testing.googleblog.com/2010/12/test-sizes.html |
| `g-flaky` | https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html |
| `g-e2e` | https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html |
| `dora/<page>` | `https://dora.dev/capabilities/<page>/` |
| `gha-cache` | https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching |
| `gha-syntax` | https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax |
| `gha-artifacts` | https://docs.github.com/en/actions/tutorials/store-and-share-data |
| `gha-billing` | https://docs.github.com/en/billing/concepts/product-billing/github-actions |
| `gha-prices` | https://docs.github.com/en/billing/reference/actions-runner-pricing |
| `gh/<page>` | `https://cli.github.com/manual/<page>` |
| `pytest/<page>` | `https://docs.pytest.org/en/stable/<page>.html` |
| `xdist/<page>` | `https://pytest-xdist.readthedocs.io/en/stable/<page>.html` |
| `pw/<page>` | `https://playwright.dev/docs/<page>` |
| `cov/<page>` | `https://coverage.readthedocs.io/en/latest/<page>.html` |

"(ours)" marks our own advice. Prices and limits change: check them before quoting.

## Coverage

- Read the report for its gaps. Low coverage proves code is untested; high coverage proves only that lines ran, not that anyone checked the result. [g-coverage; swe/ch11]
- Ask of each gap: how costly is failure, how often does the code change, how long will it live? [g-coverage]
- No number suits every project. Google's loose guide is 60% acceptable, 75% commendable, 90% exemplary; for a single change, 90% is a sensible floor. [g-coverage]
- Fowler expects high 80s or 90s from thoughtful testing, worries below half, and distrusts figures near 100%. [f-coverage]
- A target tends to become a ceiling. [swe/ch11]
- Measure branches as well as lines: an `if` that was never false still shows full line coverage. [cov/branch]
- Big tests inflate coverage by touching code they never check. Report small tests separately, then look at the total. [swe/ch11; g-coverage]
- To judge the checks themselves, break the code on purpose (mutation testing) and see whether a test notices. [g-coverage; f-ci]

## Balance

- Sort by what a test needs. Small: one process, no network, disk or sleeping. Medium: one machine, localhost only. Large: anything. [swe/ch11]
- Google's 2010 time limits: 60, 300 and 900+ seconds. A unit test is slow at 0.1 seconds. [g-sizes; g-e2e]
- Starting mixes: 70/20/10 (unit, integration, end-to-end) in 2015, about 80/15/5 in the later book. Rough guides both. [g-e2e; swe/ch11]
- Bad shapes: mostly end-to-end (ice cream cone), or little in the middle (hourglass). [g-e2e; swe/ch11]
- The shape follows from cost. Where high-level tests are quick, dependable and cheap to change, you need fewer low ones. [f-pyramid]
- Reserve end-to-end tests for the few journeys that carry the product's value. [pyramid]
- If only a large test catches a bug, add a smaller one that catches it too. [pyramid; dora/test-automation]

## Duplicates

Suspects:

- A high-level test repeats edge cases already settled lower down. Keep only what the lower one cannot see, such as the real route answering. [pyramid]
- One small change to the code turns many tests red. [f-coverage; dora/test-automation]
- Same action and expected result under another name, or cases that all take one branch. (ours)

Not duplicates:

- A shared library tested directly and through its users: the overlap protects you if a user is removed. [swe/ch12]
- Repeated lines that keep each test readable. [swe/ch12]
- The same check in a second browser, if that browser has its own bugs. (ours)

Proof before deleting (ours):

1. Write down the behaviour each test protects and the failure it would report. They must match.
2. Record which tests run each line, using coverage contexts.
3. Run the suite without the suspect. Branch coverage must not fall. This alone proves nothing.
4. Break the line it protects. Check that the suspect fails, then that another test fails for the same reason without it. Restore the line. Repeat for every assertion.
5. Delete it in a small change that names the surviving test. If any step fails, keep it, or move its unique check lower.

## Repeated setup

- Measure first: seconds preparing against seconds testing, per job. When preparation wins, fix that before touching tests. (ours)
- Widen an expensive pytest fixture from `function` to `class`, `module`, `package` or `session`, but only if tests leave it unchanged. [pytest/how-to/fixtures; f-flaky]
- With xdist, every worker builds its own session fixture. Use a file lock to build once, and `--dist loadscope` or `loadfile` to keep sharers together. For uneven tests, try `worksteal`. [xdist/how-to; xdist/distribution]
- For databases, roll back a transaction after each test, or copy a prepared file. [f-flaky]
- In Playwright, sign in once and reuse the saved state. If tests change server data, use one account per worker. Never commit the state file. [pw/auth]
- Build once, upload the result, and let later jobs download it. [gha-artifacts]
- Key dependency caches on the lockfile's hash. Entries unused for 7 days go, and 10 GB per repository is the default limit. A cache saved by a pull request can't serve other ones, so let `main` fill it. [gha-cache]
- Time the restore too. Playwright advises against caching browsers, because restoring takes about as long as downloading. Install only those you test. [pw/ci; pw/best-practices]

### One job or many

- GitHub rounds each job up to a whole minute. A standard two-core Linux minute costs $0.006 and a macOS one $0.062; standard runners are free for public repositories. [gha-prices; gha-billing]
- So merge tiny jobs that share a setup: six 10-second jobs bill 6 minutes, and together perhaps 1. (ours)
- Shards buy waiting time with money. With 1 minute of setup and 8 of tests, one job bills 9 minutes; four shards finish in about 3 and bill 12. (ours)
- Fill the machine's cores before adding machines. (ours) Playwright, though, recommends one worker on CI for stability, then shards. [pw/ci]
- Playwright shards by file unless `fullyParallel` is on, so one huge file spoils the split. [pw/test-sharding]

## How long, and what runs when

- Aim for a few minutes, 10 at most, for the checks people wait on, locally and in CI. [dora/continuous-integration; dora/test-automation; f-ci]
- Stage tests by speed and scope, not by name: quick ones first. Slow ones can follow on the last good build. [pyramid; f-ci]
- When a later stage finds a bug, add a test to the first. [f-ci]
- Test other people's services against a double, and check the double against the real thing on a schedule. [f-integration; f-flaky]
- Cancel superseded runs with `concurrency` and `cancel-in-progress: true`, grouped by workflow and branch. (ours: never for deployments.) [gha-syntax]
- Path filters save whole runs, but a required check skipped that way stays pending and blocks the merge. [gha-syntax] Let a small job decide instead. (ours)
- `--only-changed` gives an early answer but can miss tests: follow it with the full suite. [pw/ci]
- Set time limits. A GitHub job may otherwise run for 360 minutes. [gha-syntax]

## Flaky tests

- Flaky means passing and failing on the same code. In 2016, about 1.5% of Google's runs did, and 84% of its new failures involved such a test. The later book gives 0.15%, and says trust fades near 1%. [g-flaky; swe/ch11]
- Quarantine quickly, with a limit, for example eight tests or one week. [f-flaky]
- Retries hide the cause and delay real failures. Count every pass on retry as a fault. [swe/ch11; g-flaky] (counting: ours)
- Usual causes: shared state, fixed sleeps, live services, the clock, leaks. Wait for the event, fake the clock, isolate the data. This often saves time too. [f-flaky; swe/ch14]
- If another test covers the behaviour, delete the flaky one; otherwise rewrite it lower down. [pytest/explanation/flaky]

## Never cut for speed

- The only test of a behaviour you would hate to break, including failure handling, security and accessibility. [swe/ch11]
- The test that came with a bug fix, without the full proof above. (ours)
- The last test against the real database, configuration or start-up: fakes can't vouch for those. [swe/ch14]
- Isolation between tests. [f-flaky]
- The full run before release. (ours)

## Commands

From the docs:

```sh
pytest --durations=10 --durations-min=1.0        # slowest tests [pytest/how-to/usage]
gh run view 12345                                # one run's jobs [gh/gh_run_view]
```

Ours, built from documented options and tried on 30 December 2026:

```sh
# setup, call and teardown times, smallest included
pytest --durations=0 -vv
# which tests run each line (needs pytest-cov)
pytest --cov=PACKAGE --cov-branch --cov-context=test && coverage html --show-contexts
# recent run lengths in seconds, queueing between jobs included
gh run list -L 50 --status success --json workflowName,startedAt,updatedAt \
  --jq '.[] | [((.updatedAt|fromdate)-(.startedAt|fromdate)), .workflowName] | @tsv'
# slowest steps of one run: setup or tests?
gh run view RUN_ID --json jobs --jq '.jobs[] | .name as $j | .steps[] | select(.conclusion != "skipped")
  | [((.completedAt|fromdate)-(.startedAt|fromdate)), $j, .name] | @tsv' | sort -rn | head -20
# billed minutes of one run, estimated: the billing page decides
gh run view RUN_ID --json jobs --jq '[.jobs[] | select(.conclusion != "skipped")
  | ((.completedAt|fromdate)-(.startedAt|fromdate))/60 | ceil] | {jobs: length, billed_minutes: add}'
```

## Gaps

- No source gives a proof for deleting a test, a good ratio of setup to testing, or a price for waiting. Those parts are ours.
- Google's figures come from a huge codebase and are years old. Don't treat them as targets.
- The sources disagree on counting large tests in coverage; we report both.
- Tools covered: pytest, Playwright and GitHub Actions. Xcode and Gradle are not.
