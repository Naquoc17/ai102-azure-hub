// AI-102 Azure AI Hub — Shared Infrastructure
// Deploy: az deployment sub create --location eastus --template-file infrastructure/main.bicep --parameters infrastructure/parameters/dev.bicepparam
//
// Exam: CQ043 — Private endpoint on VNet restricts AI service to VNet only
// Exam: CQ044 — Cognitive Services Contributor role for key management
// Exam: CQ005 — Multi-service (kind=CognitiveServices) uses single key for all AI services

targetScope = 'subscription'

@description('Environment name (dev, prod)')
param environment string = 'dev'

@description('Primary Azure region')
param location string = 'eastus'

@description('Project prefix for resource naming')
param projectPrefix string = 'ai102-hub'

var resourceGroupName = 'rg-${projectPrefix}'
var tags = {
  project: 'ai102-azure-hub'
  environment: environment
  'managed-by': 'bicep'
}

resource rg 'Microsoft.Resources/resourceGroups@2024-03-01' = {
  name: resourceGroupName
  location: location
  tags: tags
}

// Managed Identity — AI-102 L03: Managed Identity replaces hardcoded keys
module managedIdentity 'modules/managed-identity.bicep' = {
  name: 'managed-identity'
  scope: rg
  params: {
    name: 'id-${projectPrefix}'
    location: location
    tags: tags
  }
}

// Key Vault — store all secrets; Managed Identity gets read access
// Exam: CQ044 — Cognitive Services Contributor for key regeneration
module keyVault 'modules/keyvault.bicep' = {
  name: 'keyvault'
  scope: rg
  params: {
    name: 'kv-${projectPrefix}'
    location: location
    tags: tags
    managedIdentityPrincipalId: managedIdentity.outputs.principalId
  }
}

// Storage Account — documents, images, knowledge store projections
module storage 'modules/storage.bicep' = {
  name: 'storage'
  scope: rg
  params: {
    name: 'st${replace(projectPrefix, '-', '')}${environment}'
    location: location
    tags: tags
    managedIdentityPrincipalId: managedIdentity.outputs.principalId
  }
}

// Application Insights — centralized telemetry
// Exam: CQ033 — Diagnostic settings → Log Analytics workspace
module appInsights 'modules/appinsights.bicep' = {
  name: 'appinsights'
  scope: rg
  params: {
    name: 'appi-${projectPrefix}'
    location: location
    tags: tags
  }
}

// Multi-service AI Services (F0) — Language + Vision + Speech + Translator
// Exam: CQ005 — kind=CognitiveServices → single key, multiple services
// Exam: CQ009 — create_resource('ComputerVision', 'F0', region)
resource multiServiceAI 'Microsoft.CognitiveServices/accounts@2024-04-01-preview' = {
  name: 'ai-services-${projectPrefix}'
  location: location
  tags: tags
  kind: 'CognitiveServices'                      // multi-service — NOT 'ComputerVision' or 'Language'
  sku: { name: 'F0' }                            // free tier — 5K calls/month per service
  identity: { type: 'SystemAssigned' }
  properties: {
    customSubDomainName: 'ai-services-${projectPrefix}'  // Exam: CQ057 — required for AAD token auth
    publicNetworkAccess: 'Enabled'               // change to Disabled + private endpoint in production
    networkAcls: {
      defaultAction: 'Allow'                     // Exam: CQ049/CQ063/CQ068 — restrict to VNet in prod
    }
  }
}

output resourceGroupName string = rg.name
output keyVaultUrl string = keyVault.outputs.vaultUri
output managedIdentityClientId string = managedIdentity.outputs.clientId
output aiServicesEndpoint string = multiServiceAI.properties.endpoint
output storageAccountName string = storage.outputs.accountName
output appInsightsConnectionString string = appInsights.outputs.connectionString
