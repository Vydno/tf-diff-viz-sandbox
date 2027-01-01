# Scenarios and runs

For Vydno/tf-diff-viz#22, on 2027-01-01, action at `c0d6216d70d345a0aa2efbfa3162c9ba7c150a2b`.
The first round, at `2dd255598db687ac90ccb95f48f428ba89deee94`, is in [this report](https://github.com/Vydno/tf-diff-viz/issues/22#issuecomment-8285681107).

| Scenario | Result | Links |
| --- | --- | --- |
| `single-workspace.yml` as written: `plan: infra/tfplan` with `working-directory: infra` | Works, Vydno/tf-diff-viz#51 is fixed. Comment, check run and job summary as documented | [PR 1](https://github.com/Vydno/tf-diff-viz-sandbox/pull/1), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181484207) |
| `matrix.yml` as written, `expected-workspaces: ${{ needs.discover.outputs.selected }}` | Works. Markdown and HTML in a workspace name and in addresses stay plain text in the comment | [PR 2](https://github.com/Vydno/tf-diff-viz-sandbox/pull/2), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181491749) |
| `r2-monorepo.yml` as written | Works. A change in `modules/` picked the watching roots. The marker for `show-sensitive` is only in `index.html` of `out-dir` and `site-dir`; the uploaded model, job summary files and comment are masked | [PR 6](https://github.com/Vydno/tf-diff-viz-sandbox/pull/6), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181503553) |
| Comma in a workspace name | Works, Vydno/tf-diff-viz#53 is fixed. `["one, two"]` is one workspace, none missing, all checks green | [PR 10](https://github.com/Vydno/tf-diff-viz-sandbox/pull/10), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181486329) |
| Failed matrix leg, next to the comma name | As documented. Only `broken` is called out as missing; the summary check and the `comment` job are red | [PR 3](https://github.com/Vydno/tf-diff-viz-sandbox/pull/3), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181493599) |
| Second push | The same comment was edited: PR 1, 2 and 10 got two pushes at the new commit, each still has its one comment | [PR 1](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181996351), [PR 2](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53182002306), [PR 10](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181997446) |
| Fork, plain single workflow | As documented. Plan and artifact work; the comment and both check runs are skipped with warnings, job green. The monorepo workflow is skipped by its `if:` | [PR 9](https://github.com/Vydno/tf-diff-viz-sandbox/pull/9), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181527290), [monorepo](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181527535) |
| Fork, `fork-safe.yml` | Works. The trusted run found the pull request, edited its comment and published the check | [PR 8](https://github.com/Vydno/tf-diff-viz-sandbox/pull/8), [plan](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181525961), [trusted](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181562648) |
| Root workspace without a `name` (`dir: .`, `./` and `/`) | As documented, `discover` fails: "workspaces[0].dir is the repository root, so the workspace needs a `name`. Add one." With a name, `dir: .` passes in `mode: all`; the rest is Vydno/tf-diff-viz#57 | [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181467782) |
| Smoke: big plan, 1,780 changes | Same sizes as before: comment 63,519 characters, check run text 65,001 bytes, aggregate check summary 65,011, job summary 906,149 | [PR 4](https://github.com/Vydno/tf-diff-viz-sandbox/pull/4), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181496886) |
| Smoke: 1,780 + 4,000 changes | Works. Comment 63,392 characters, aggregate check summary 64,908 bytes, check run texts 64,881 and 65,001 | [PR 5](https://github.com/Vydno/tf-diff-viz-sandbox/pull/5), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181500356) |
| Smoke: `fail-on` x plan (16 combinations), `workspace-url`, `comment` modes, `site-dir` refusals, Windows, scope `manual` | All as documented | [PR 7](https://github.com/Vydno/tf-diff-viz-sandbox/pull/7), [run](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181507757), [manual](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181443798) |

## Uploads to the live staging bucket

For Vydno/tf-diff-viz#78, on 2027-01-02, action at `606335b9debf162ed163f48bdea3c1cadcacdf81`. The bucket key is in the
GitHub environment `live-staging`. A step after each upload lists the run's keys, names only.

| Scenario | Result | Links |
| --- | --- | --- |
| `r2-single-workspace.yml`, slug `single`, two commits | Works. Each run put `index.html`, `run.json` and its index entry in the bucket | [PR 11](https://github.com/Vydno/tf-diff-viz-sandbox/pull/11), [first](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53216494026), [second](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53216617326) |
| `r2-matrix.yml`, slugs `staging` and `production`, two commits | Works, the same three keys per workspace. The comment links to `/view/...` | [PR 11](https://github.com/Vydno/tf-diff-viz-sandbox/pull/11), [first](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53216494053), [second](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53216617238) |
| Both workflows on one pull request | With the default `marker` the later comment replaced the other. `r2-single-workspace.yml` now has `marker: tf-diff-viz-single`, and there are two comments | the same |
| Secrets in the logs | Key id and secret show as `***` in all four runs | the same |

Not seen from here, since the pages are behind Access: the Worker's pages themselves, its CPU time and its R2 call count.
Not run: a pull request from a fork. Both workflows carry the `if:` that skipped the monorepo workflow for
[a fork](https://github.com/Vydno/tf-diff-viz-sandbox/actions/runs/53181527535), and GitHub gives a fork's run no environment secrets.

## Not verified

- `s3-single-workspace.yml` and the AWS login of all three cloud examples: no credentials exist.
- How GitHub's run page displays the job summaries, above all one of about 1 MB: it needs a signed-in browser. Only the file sizes on the runner were measured.
- Approval of fork workflows for a first-time contributor: the fork's owner is an admin of the organisation.
- "Re-run failed jobs", a pull request closed during the plan, one branch open against two bases, required checks in branch protection, aggregate with `fail-step: false`.
- Not repeated at this commit: "Re-run all jobs", and a new push to a fork while its plan runs. Both worked at `2dd2555`.
- A named root workspace with the examples' wiring (Vydno/tf-diff-viz#57).
- The fixes for Vydno/tf-diff-viz#38 (CLI) and Vydno/tf-diff-viz#39 (page without scripts) were not tested here. Only seen: the uploaded page contains the "script did not run" note.

## Notes

- The workflows follow `examples/` at the pinned commit, without cloud login and, except for the two `r2-*.yml`, without the upload. They also have path filters, their own names and concurrency groups, `max-resources` in `matrix.yml`, and steps that measure or inspect files.
- `r2-matrix.yml` and `r2-single-workspace.yml` run on a pull request that touches `live/`. Reports expire from the bucket; push to `s11-live` to fill it again.
- To run a scenario again, push to its branch or re-run its workflow; `root.yml` and the manual part of `options.yml` start with `workflow_dispatch`. Leave the pull requests open.
