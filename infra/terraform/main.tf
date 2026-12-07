# Unapplied Terraform. terraform apply is not-run on this workstation.

terraform {
  required_version = ">= 1.5.0"
}

variable "workspace_host" {
  type    = string
  default = ""
}

output "applied" {
  value = false
}

output "notice" {
  value = "SYNTHETIC_MOSAIC_NOT_A_DATABRICKS_CUSTOMER"
}
