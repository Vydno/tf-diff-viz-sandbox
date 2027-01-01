"""Writes the terraform.tfstate files of this sandbox.

Every resource is made up (null_resource, terraform_data), so the plans have
updates, replaces and destroys without an apply ever having run.
"""
import json
import pathlib

NULL = 'provider["registry.terraform.io/hashicorp/null"]'
DATA = 'provider["terraform.io/builtin/terraform"]'


def ttype(v):
    if isinstance(v, dict):
        return ["object", {k: ttype(x) for k, x in v.items()}]
    return "string"


def null(name, instances):
    """instances: {index_key or None: triggers}"""
    return {"mode": "managed", "type": "null_resource", "name": name, "provider": NULL, "instances": [
        {**({} if k is None else {"index_key": k}), "schema_version": 0,
         "attributes": {"id": str(1000 + i), "triggers": t}, "sensitive_attributes": []}
        for i, (k, t) in enumerate(instances.items())]}


def data(name, instances):
    """instances: {index_key or None: input}"""
    def dyn(v):
        return {"value": v, "type": ttype(v)}
    return {"mode": "managed", "type": "terraform_data", "name": name, "provider": DATA, "instances": [
        {**({} if k is None else {"index_key": k}), "schema_version": 0,
         "attributes": {"id": f"00000000-0000-0000-0000-{i:012d}", "input": dyn(v), "output": dyn(v),
                        "triggers_replace": None}, "sensitive_attributes": []}
        for i, (k, v) in enumerate(instances.items())]}


def write(directory, resources):
    state = {"version": 4, "terraform_version": "1.5.0", "serial": 1,
             "lineage": "00000000-0000-0000-0000-000000000000", "outputs": {},
             "resources": resources, "check_results": None}
    pathlib.Path(directory, "terraform.tfstate").write_text(json.dumps(state, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


SPECIAL = json.loads(pathlib.Path("special-keys.json").read_text(encoding="utf-8"))


def mixed(directory):
    write(directory, [
        null("web", {None: {"image": "old"}}),
        null("legacy", {None: {"why": "no longer in the configuration"}}),
        data("config", {None: {"size": "small", "team": "a"}}),
    ])


# Uploaded to the live staging bucket by the r2-*.yml workflows.
write("live/single", [
    null("web", {None: {"image": "app:1.4.0"}}),
    data("bucket", {None: {"name": "app-assets", "versioning": "off"}}),
    null("cron", {None: {"schedule": "hourly"}}),
])
for env, size in (("staging", "small"), ("production", "medium")):
    write(f"live/matrix/{env}", [
        null("web", {"a": {"image": "app:1.4.0"}, "b": {"image": "app:1.4.0"}}),
        data("database", {None: {"size": size, "backups": "7 days"}}),
        null("legacy", {None: {"why": "old load balancer"}}),
    ])

mixed("infra")
mixed("fork-infra")
mixed("envs/staging")
mixed("roots/app")
mixed("options/destroy")
write("options/nochange", [null("same", {None: {"image": "same"}})])

write("envs/special", [null("odd", {k: {"text": "old " + k} for k in SPECIAL})])

# 1,500 updates that share a tag change, 120 replaces, 60 destroys.
write("envs/big", [
    data("item", {i: {"name": f"item-{i}", "tag": "old", "note": "x" * 120} for i in range(1500)}),
    null("node", {i: {"image": "old"} for i in range(120)}),
    null("gone", {i: {"image": "old"} for i in range(60)}),
])
secret = data("login", {None: {"user": "app", "password": "TFDV-MARKER-before-5b1e"}})
secret["instances"][0]["sensitive_attributes"] = [
    [{"type": "get_attr", "value": a}, {"type": "get_attr", "value": "password"}] for a in ("input", "output")]
write("roots/secret", [secret])
