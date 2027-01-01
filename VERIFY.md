# Scenarios and runs

For Vydno/tf-diff-viz#22, on 2027-01-01, action at `2dd255598db687ac90ccb95f48f428ba89deee94`.

| Scenario | Result | Links |
| --- | --- | --- |
| Examples as written (binary plan, relative path, `working-directory`) | **Fails**, Vydno/tf-diff-viz#51. Everything below uses an absolute `plan` path instead | [single](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164386879), [matrix](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164389929), [monorepo](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164424460) |
| Single workspace: comment, check run, job summary written | As documented | [PR 1](https://github.com/Vydno/tf-diff-viz-sandbox/pull/1), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165171439) |
| Matrix, Markdown/HTML in the label and addresses | Comment and check run render as plain text: no image, mention, link or tag from the plan | [PR 2](https://github.com/Vydno/tf-diff-viz-sandbox/pull/2), [check run](https://github.com/Vydno/tf-diff-viz-sandbox/runs/164636310652) |
| Failed matrix leg | Called out in the comment, summary check red | [PR 3](https://github.com/Vydno/tf-diff-viz-sandbox/pull/3), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164689235) |
| Comma in a workspace name | **Mismatch**, Vydno/tf-diff-viz#53 | [PR 10](https://github.com/Vydno/tf-diff-viz-sandbox/pull/10), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53166480849) |
| Big plan, 1,780 changes | Summary format in the comment: 63,519 characters. Check run text 65,001 bytes, aggregate check summary 65,011 bytes. Job summary keeps the full diff, 906,149 bytes | [PR 4](https://github.com/Vydno/tf-diff-viz-sandbox/pull/4), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164692448) |
| 1,780 + 4,000 changes, long non-ASCII addresses | Comment 63,393 characters. Aggregate check summary 64,908 bytes, check run text 64,881 and 65,001. Job summaries 1,044,464 and 1,044,233 bytes (limit 1,048,576) | [PR 5](https://github.com/Vydno/tf-diff-viz-sandbox/pull/5), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165865687) |
| Second push, then re-run of all jobs | The same comment was edited each time (PR 1, 2, 6). After a re-run the latest check list has one check per name; GitHub keeps the earlier attempt's under `filter=all` | [run 1, attempt 2](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165171439), [run 2, attempt 2](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165175144), [run 6, attempt 2](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165180951) |
| Monorepo: discover, plan, aggregate, `site-dir`, `workspace-url` | A change in `modules/` picked both watching roots; links use the template | [PR 6](https://github.com/Vydno/tf-diff-viz-sandbox/pull/6), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164699385) |
| `show-sensitive` | Marker only in `index.html` of `out-dir` and `site-dir`. Not in the 3 downloaded artifacts, logs, comment, check runs, job summary files, `run.json` or `index/`. With the flag off: nowhere | [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165180951) |
| `fail-on` (4 values) x plan (no change, create, destroy, errored), report with `fail-step` true and false, aggregate with true | All 16 combinations as documented. Not tried: aggregate with `fail-step: false` | [PR 7](https://github.com/Vydno/tf-diff-viz-sandbox/pull/7), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164701696) |
| `workspace-url`: path, query, no `{slug}`, slug in host, credentials, ftp, two equal slugs | As documented: unusable ones ignored with a warning, `base-url` used | [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164701696) |
| `comment`: upsert, recreate, new, none | As documented | [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164701696) |
| `site-dir` refusals: foreign file, symbolic link (Linux only), same slug, bad `pr-number`, `pr-number` without `head-sha`; scope `manual` | As documented | [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164701696), [manual](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164696044) |
| Windows runner with `site-dir` | Same tree as on Linux, `/` in `site-path` and `run.json`; page equals the `out-dir` page | [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53164701696) |
| Fork, plain single workflow | Plan, job summary step and artifact work. Comment and both check runs are skipped with warnings, job green. The monorepo workflow is skipped by its `if:` | [PR 9](https://github.com/Vydno/tf-diff-viz-sandbox/pull/9), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165239798) |
| Fork, `examples/fork-safe.yml` | The trusted run found the PR with `pull-requests: write`, downloaded the artifact by name, posted comment and check | [PR 8](https://github.com/Vydno/tf-diff-viz-sandbox/pull/8), [plan](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165234909), [trusted](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165262668) |
| Fork, new push during the plan | The old commit's trusted run stopped: "No open pull request has b5f13ab... as its head". The new one updated the comment | [stopped](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165505557), [new](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53165571278) |

## Not verified

- How GitHub's run page displays the job summaries: it needs a signed-in browser. Checked instead: the file sizes on the runner, and for PR 2 that the aggregate summary has the same text as the comment and renders cleanly through GitHub's Markdown API. Whether the page shows a summary of about 1 MB in full is open.
- Approval of fork workflows for a first-time contributor: the fork's owner is an admin of the organisation, and no approval was asked for.
- "Re-run failed jobs" (only "Re-run all jobs" was tried), a pull request closed during the plan, and one branch open against two bases.
- `r2-matrix.yml`, the cloud login and the upload to R2: no secrets exist.
- Required checks in branch protection.

## Notes

- Workflows give `plan` as `${{ github.workspace }}/...` because of Vydno/tf-diff-viz#51. After the fix, drop that prefix to test the documented form. `r2-matrix.yml` still has the documented form.
- `r2-matrix.yml` is off: `workflow_dispatch` only, and its jobs skip without a pull request. Its header says how to turn it on.
- To run a scenario again, push to its branch or re-run its workflow. Leave the pull requests open.
