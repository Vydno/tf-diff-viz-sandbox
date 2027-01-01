# terraform.tfstate next to this file is made up by gen.py.
resource "null_resource" "web" {
  triggers = { image = "app:1.4.0" }
}

resource "terraform_data" "bucket" {
  input = { name = "app-assets", versioning = "off" }
}

resource "null_resource" "cron" {
  triggers = { schedule = "hourly" }
}
