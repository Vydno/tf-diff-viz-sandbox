# terraform.tfstate next to this file is made up by gen.py.
resource "null_resource" "web" {
  for_each = toset(["a", "b"])
  triggers = { image = "app:1.5.0" }
}

resource "terraform_data" "database" {
  input = { size = "medium", backups = "14 days" }
}

resource "null_resource" "legacy" {
  triggers = { why = "old load balancer" }
}
