# tf-diff-viz-sandbox

**A test sandbox, nothing else.** It runs the GitHub Action
[Vydno/tf-diff-viz](https://github.com/Vydno/tf-diff-viz) on real `terraform plan`
output to see what GitHub does with it. All resources are `null`, `random`, `local`
and `terraform_data`; the state files are made up by `gen.py`; the "secret" in
`roots/secret` is an invented marker string.

The two `r2-*.yml` workflows plan `live/` and upload the reports to the staging bucket of
the [History Worker](https://github.com/Vydno/tf-diff-viz/tree/main/cf-worker). Their
bucket key is in the GitHub environment `live-staging`; nothing in the repository is a
credential, and a pull request from a fork skips both workflows.

`VERIFY.md` lists the scenarios and their runs.

The actions are pinned to a commit. To move to the release:

```bash
sed -i.bak -E 's#(uses: Vydno/tf-diff-viz(/[a-z]+)?)@[0-9a-f]{40}#\1@v1#' .github/workflows/*.yml && rm .github/workflows/*.bak
```
