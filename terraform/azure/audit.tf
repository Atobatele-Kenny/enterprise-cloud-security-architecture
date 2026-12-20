data "azurerm_client_config" "current" {}
resource "azurerm_log_analytics_workspace" "audit" {
  name                = "law-${var.storage_account_name}"
  location            = azurerm_resource_group.security.location
  resource_group_name = azurerm_resource_group.security.name
  sku                 = "PerGB2018"
  retention_in_days   = 90
}
resource "azurerm_monitor_diagnostic_setting" "subscription" {
  name                       = "security-reference-activity"
  target_resource_id         = "/subscriptions/${data.azurerm_client_config.current.subscription_id}"
  log_analytics_workspace_id = azurerm_log_analytics_workspace.audit.id
  enabled_log {
    category = "Administrative"
  }
  enabled_log {
    category = "Security"
  }
  enabled_log {
    category = "Policy"
  }
}
