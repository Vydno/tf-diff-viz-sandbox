# 4,000 creates with long non-ASCII addresses: one line per change is already
# over 1 MiB, so every output has to fall back to the summary format.
# Locals, because terraform works them out once and for_each for every instance.
locals {
  word = join("", [for j in range(18) : "документ"])
  keys = toset(flatten([for i in range(40) : [for k in range(100) : "${i * 100 + k}-${local.word}"]]))
  text = join("", [for j in range(40) : "приклад "])
}

resource "terraform_data" "doc" {
  for_each = local.keys
  input    = { text = local.text }
}
