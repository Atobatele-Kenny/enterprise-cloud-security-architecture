terraform {
  required_version = ">= 1.6"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}
provider "azurerm" {
  features {}
}
variable "location" {
  type    = string
  default = "uksouth"
}
variable "storage_account_name" {
  type = string
}
resource "azurerm_resource_group" "security" {
  name     = "rg-security-reference"
  location = var.location
}
resource "azurerm_storage_account" "protected" {
  name                            = var.storage_account_name
  resource_group_name             = azurerm_resource_group.security.name
  location                        = azurerm_resource_group.security.location
  account_tier                    = "Standard"
  account_replication_type        = "LRS"
  min_tls_version                 = "TLS1_2"
  https_traffic_only_enabled      = true
  allow_nested_items_to_be_public = false
  public_network_access_enabled   = false
  shared_access_key_enabled       = false
  blob_properties {
    versioning_enabled = true
  }
}
