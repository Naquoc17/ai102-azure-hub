# P1 — Infrastructure & Security (24 Questions)

> **Build Phase:** P1 — Deploy, secure, and monitor Azure AI resources  
> **Linked code:** `infrastructure/main.bicep`, `src/shared/auth.py`, `src/shared/config.py`  
>
> **Study workflow:**
> 1. Read each scenario below — answer in your head BEFORE looking at the answer block
> 2. Check answer + key_concept
> 3. Find the corresponding comment in the Bicep/Python code

---

## Theme: Multi-service Resources

### CQ005 — hotspot
**Scenario:** Need one resource for sentiment analysis + OCR with single key/endpoint and consolidated billing. Must also support Computer Vision in the future. Complete the HTTP request.

> Try to answer: What HTTP method? What `kind` value?

<details>
<summary>Answer</summary>

**Box1: PUT** — creates new resources (not PATCH/POST)  
**Box2: CognitiveServices** — multi-service kind; NOT "Language" or "ComputerVision"

**Key concept:** `kind=CognitiveServices` = multi-service resource; one endpoint+key covers Language, Vision, Speech, Translator. Provisioning via ARM = PUT.  
**Exam signal:** "single key and endpoint" | "consolidate billing" | "multiple services"  
**Code:** `infrastructure/main.bicep` → `kind: 'CognitiveServices'`

</details>

---

### CQ055 — hotspot
**Scenario:** Use HTTP PUT to create a multi-service resource for sentiment + OCR. Subscription ID: `8d3591aa-96b8-4737-ad09-00f9b1ed35ad`. Complete the URL path.

> Try to answer: What goes in the subscription segment? What provider?

<details>
<summary>Answer</summary>

**Box1:** `subscriptions/8d3591aa-96b8-4737-ad09-00f9b1ed35ad`  
**Box2:** `Microsoft.CognitiveServices`

**Key concept:** ARM URL pattern: `/subscriptions/{id}/resourceGroups/{rg}/providers/Microsoft.CognitiveServices/accounts/{name}`  
**Exam signal:** "HTTP request to create resource" | "subscription ID"

</details>

---

### CQ009 — multiple_choice
**Scenario:** Call `create_resource()` to create a **free** Computer Vision resource in West US for automatic image captioning.

```
A. create_resource(client, 'res1', 'ComputerVision', 'F0', 'westus')
B. create_resource(client, 'res1', 'CustomVision.Prediction', 'F0', 'westus')
C. create_resource(client, 'res1', 'ComputerVision', 'S0', 'westus')
D. create_resource(client, 'res1', 'CustomVision.Prediction', 'S0', 'westus')
```

<details>
<summary>Answer</summary>

**A**

**Key concept:** `ComputerVision` = caption/image analysis (NOT `CustomVision`); `F0` = free tier; service `kind` strings are case-sensitive.  
**Exam signal:** "captions of images" | "free" → F0

</details>

---

### CQ010 — multiple_choice
**Scenario:** `POST /regenerateKey` with body `{"keyName":"Key2"}` executed successfully. What is the result?

```
A. A key was generated in Azure Key Vault
B. A new query key was generated
C. Primary and secondary keys were rotated
D. The secondary subscription key was reset
```

<details>
<summary>Answer</summary>

**D**

**Key concept:** Key1 = primary, Key2 = secondary. `regenerateKey` resets ONLY the specified key, not both.  
**Exam signal:** `keyName: Key2` | `regenerateKey`

</details>

---

## Theme: Networking & Access Control

### CQ043 — simulation
**Scenario:** App will be deployed to VNet1. Ensure **only VMs on VNet1** can access `caption12345678` (Cognitive Services resource).

<details>
<summary>Answer</summary>

`caption12345678` → Settings → **Networking** → **Private endpoints** → Add → Name: caption12345678, VNet: VNet1, Subnet: any, Integrate with private DNS: Yes → OK

**Key concept:** Private endpoint on VNet restricts the AI service to that VNet only. More restrictive than VNet rules.  
**Exam signal:** "only virtual machines on VNet1 can access"  
**Code:** `infrastructure/main.bicep` → `publicNetworkAccess: 'Disabled'` + private endpoint

</details>

---

### CQ049 — multiple_choice
**Scenario:** Only resources in vnet1 should access Language service resource `ta1`. What do you configure?

```
A. a network security group (NSG) for vnet1
B. Azure Firewall for vnet1
C. the virtual network settings for ta1
D. a Language service container for ta1
```

<details>
<summary>Answer</summary>

**C**

**Key concept:** Configure VNet rules on the **AI service resource itself** (not on the VNet side). NSG/Firewall controls traffic differently — not the right tool for AI service restriction.  
**Exam signal:** "only resources in vnet1 can access [AI service]"

</details>

---

### CQ063 — multiple_choice
**Scenario:** Only specific Azure processes can access Language service for sensitive customer data. Minimize administrative effort.

```
A. IPsec rules
B. Azure Application Gateway
C. a virtual network gateway
D. virtual network rules
```

<details>
<summary>Answer</summary>

**D**

**Key concept:** Virtual network rules on the service = built-in, low admin overhead. IPsec/App GW/VNet GW are much heavier.  
**Exam signal:** "only specific Azure processes" | "minimize administrative effort"

</details>

---

### CQ068 — multiple_choice (multi-select)
**Scenario:** AI Service resource CSAccount1 connected to VNet1. Prevent external access, minimize admin effort. Two actions.

```
A. In VNet1, enable a service endpoint for CSAccount1
B. In CSAccount1, configure the Access control (IAM) settings
C. In VNet1, modify the virtual network settings
D. In VNet1, create a virtual subnet
E. In CSAccount1, modify the virtual network settings
```

<details>
<summary>Answer</summary>

**A, E**

**Key concept:** Two-step pattern: (A) enable service endpoint IN the VNet + (E) configure VNet rules ON the AI service.  
**Exam signal:** "prevent external access" | "service endpoint" | two actions

</details>

---

## Theme: Containers & On-Premises Deployment

### CQ007 — drag_drop
**Scenario:** Deploy containerized Anomaly Detector on local devices and on-prem datacenters. Prevent billing info from CLI histories. Control container image access with Azure RBAC. Order the steps.

> Try to order: Dockerfile / Pull image / Build / Push to ACR

<details>
<summary>Answer</summary>

1. Create a custom Dockerfile
2. Pull the Anomaly Detector container image
3. Build the image
4. **Push the image to an Azure Container Registry**

**Key concept:** Store API key/billing INSIDE Dockerfile (not CLI args) → avoids CLI history. Push to ACR for RBAC-controlled image access.  
**Exam signal:** "prevent billing...in command-line histories" | "Azure RBAC" | "container images"

</details>

---

### CQ008 / CQ065 — hotspot (duplicate question)
**Scenario:** Deploy Text Analytics Sentiment Analysis container on Azure VM using Docker. Endpoint URI: `https://contoso.cognitiveservices.azure.com`. Complete the `docker run` command.

> Try to answer: What image path? What Billing value?

<details>
<summary>Answer</summary>

**Box1 (image):** `mcr.microsoft.com/azure-cognitive-services/textanalytics/sentiment`  
**Box2 (Billing):** `https://contoso.cognitiveservices.azure.com`

**Key concept:** Container image path = `mcr.microsoft.com/azure-cognitive-services/{service}/{feature}`. Billing = the Cognitive Services endpoint URI.  
**Exam signal:** "docker run" | "Text Analytics Sentiment Analysis container"

</details>

---

### CQ051 — multiple_choice
**Scenario:** Run Anomaly Detector app in a location with **limited connectivity**. Minimize costs.

```
A. Azure Kubernetes Service (AKS)
B. Azure Container Instances
C. Kubernetes on Azure Stack Hub
D. the Docker Engine
```

<details>
<summary>Answer</summary>

**D**

**Key concept:** Docker Engine = local on-prem; no cloud compute cost; works with intermittent connectivity (only needs connectivity for billing heartbeat, not for inference).  
**Exam signal:** "limited connectivity" | "minimize costs" | local hosting

</details>

---

### CQ054 — drag_drop
**Scenario:** App scans **confidential documents** using Language service. Documents must remain on-premises. Three steps.

<details>
<summary>Answer</summary>

1. Provision an on-prem Kubernetes cluster isolated from the internet
2. Pull the Language service container image from MCR (Microsoft Container Registry)
3. Run the container and specify an API Key and Endpoint URL of the Cognitive Services resource

**Key concept:** "Disconnected containers" — process data locally; still require Azure endpoint for billing/auth; pull from MCR not Docker Hub.  
**Exam signal:** "confidential documents remain on-premises"

</details>

---

### CQ056 — multiple_choice
**Scenario:** Host Anomaly Detector in Docker container on Server1 (on-prem). Which parameter to include in `docker run`?

```
A. Fluentd    B. Billing    C. Http Proxy    D. Mounts
```

<details>
<summary>Answer</summary>

**B — Billing**

**Key concept:** Three REQUIRED parameters for any AI container: `Eula=accept`, `Billing={endpoint}`, `ApiKey={key}`. Missing any → container won't start.  
**Exam signal:** "docker run" | "on-premises" | "required parameter"

</details>

---

### CQ059 — drag_drop
**Scenario:** App detects negative comments using Sentiment Analysis API. Managed feedback must remain on company's internal network. Three actions.

<details>
<summary>Answer</summary>

1. Provision the Language service resource in Azure
2. Deploy a Docker container to an on-premises server
3. Run the container and query the prediction endpoint

**Key concept:** On-prem container pattern: provision Azure resource (billing) → deploy container locally → process data internally.  
**Exam signal:** "feedback remains on...internal network" | "Sentiment Analysis"

</details>

---

## Theme: Identity & Access Management

### CQ044 — simulation
**Scenario:** Ensure user can regenerate subscription keys of `AAA12345678`. Use **principle of least privilege**.

<details>
<summary>Answer</summary>

Assign **Cognitive Services Contributor** role to the user on `AAA12345678` via Access control (IAM).

**Key concept:** `Cognitive Services Contributor` = create/read/update/delete + manage keys. Least privilege for key management (not Owner, not User Access Administrator).  
**Exam signal:** "regenerate subscription keys" | "principle of least privilege"

</details>

---

### CQ057 — multiple_choice (multi-select)
**Scenario:** App must authenticate to Speech service using **Azure AD (Entra ID) token**. Two actions needed.

```
A. Enable a virtual network service endpoint
B. Configure a custom subdomain
C. Request an X.509 certificate
D. Create a private endpoint
E. Create a Conditional Access policy
```

<details>
<summary>Answer</summary>

**B, D**

**Key concept:** Custom subdomain (B) = required to enable AAD token auth on AI services (otherwise only key-based). Private endpoint (D) = secure connectivity.  
**Exam signal:** "authenticate...using Azure AD/Entra ID token" | Speech service  
**Code:** `infrastructure/main.bicep` → `customSubDomainName` property

</details>

---

## Theme: Monitoring & Diagnostics

### CQ033 — simulation
**Scenario:** Create Text Analytics service named `Text12345678` and enable logging so changes are stored in a Log Analytics workspace.

<details>
<summary>Answer</summary>

1. Create multi-service Cognitive Services resource (Name: Text12345678)
2. Navigate to resource → **Monitoring → Diagnostic settings**
3. Add diagnostic setting
4. Select OMS/Log Analytics workspace
5. Select Audit, RequestResponse, AllMetrics
6. Save

**Key concept:** Diagnostic settings path: resource → Monitoring → Diagnostic settings; destinations = Log Analytics, Storage, Event Hub.  
**Exam signal:** "enable logging" | "Log Analytics workspace" | "changes stored"  
**Code:** `infrastructure/modules/appinsights.bicep` → Log Analytics workspace

</details>

---

### CQ070 — multiple_choice
**Scenario:** Azure DevOps pipeline creates an Azure AI services account. Add a step to **identify** the created account. Minimize development effort.

```
A. az resource link
B. az cognitiveservices account network-rule
C. az cognitiveservices account show
D. az account list
```

<details>
<summary>Answer</summary>

**C**

**Key concept:** `az cognitiveservices account show` retrieves properties of a named Cognitive Services account including endpoint and keys.  
**Exam signal:** "identify the created Azure AI services account" | Azure CLI | DevOps pipeline

</details>

---

## Theme: Responsible AI

### CQ006 — multiple_choice (multi-select)
**Scenario:** Monitor sales system for equitable results regardless of user's location or background. Which TWO responsible AI principles apply?

```
A. transparency   B. fairness   C. inclusiveness   D. reliability and safety   E. privacy and security
```

<details>
<summary>Answer</summary>

**B, C**

**Key concept:**
- **Fairness** = no discrimination based on location/background/race
- **Inclusiveness** = consider all human races and experiences, empower everyone

**Exam signal:** "equitable results" | "regardless of location or background"

</details>

---

### CQ013 — multiple_choice ⚠️ CONFLICT
**Scenario:** Plan to **notify users** that their data has been processed by the sales system. Which responsible AI principle does this help meet?

```
A. transparency   B. fairness   C. inclusiveness   D. reliability and safety
```

> ⚠️ BQ067 (same scenario) gives answer D — this is WRONG per Microsoft docs. Trust CertyIQ.

<details>
<summary>Answer</summary>

**A — Transparency**

**Key concept:** Transparency = inform users how personal data is used, retained, and who has access. Notifying users = transparency, NOT reliability.  
**Exam signal:** "notify users that their data has been processed"  
**Conflict:** BQ067 says D (reliability) — incorrect. Microsoft Learn confirms Transparency.

</details>

---

### CQ029 — multiple_choice
**Scenario:** Bot1 uses LUIS. Must adhere to Microsoft responsible AI principle of **inclusiveness**. How to extend bot1?

```
A. Implement authentication for bot1
B. Enable active learning for lu1
C. Host lu1 in a container
D. Add Direct Line Speech to bot1
```

<details>
<summary>Answer</summary>

**D**

**Key concept:** Inclusiveness = empower everyone, including users with disabilities. Direct Line Speech channel adds voice interaction for users who cannot type.  
**Exam signal:** "responsible AI...inclusiveness" | "bot"

</details>

---

### CQ048 — multiple_choice
**Scenario:** Sentiment Analysis results from surveys will calculate **bonuses** for staff. Must meet Microsoft responsible AI principles.

```
A. Add a human review and approval step before making decisions that affect the staff's financial situation
B. Include the Sentiment Analysis results when surveys return a low confidence score
C. Use all surveys including those from customers who requested data deletion
D. Publish raw survey data to a central location
```

<details>
<summary>Answer</summary>

**A**

**Key concept:** Accountability + Fairness: human oversight required before consequential decisions (financial impact on real people). Low confidence = more reason to review, not ignore.  
**Exam signal:** "bonuses" | "financial situation" | "responsible AI principles"

</details>

---

### BQ067 — multiple_choice ⚠️ CONFLICT (duplicate of CQ013)
**Scenario:** Plan to notify users that their data has been processed. Which responsible AI principle?

> This is the Braindump version of CQ013. The braindump answer is D — **wrong**. Answer is A (Transparency).

<details>
<summary>Answer</summary>

**A — Transparency** (same as CQ013)

**Conflict:** Braindump answer = D (reliability and safety). CertyIQ = A (Transparency). Microsoft Learn confirms Transparency.  
**Lesson:** When you see this scenario on exam → Transparency. "Notify users about data" = transparency, always.

</details>

---

## Module Implementation Checklist

After studying all 24 questions, implement `01-infrastructure`:

- [ ] Deploy `infrastructure/main.bicep` (RG + Key Vault + Managed Identity + Storage + App Insights + AI Services F0)
- [ ] Verify `az cognitiveservices account show --name ai-services-ai102-hub --resource-group rg-ai102-hub`
- [ ] Confirm `src/shared/auth.py` works: `python -c "from src.shared.auth import get_credential; print(get_credential())"`
- [ ] Confirm Key Vault secret access via Managed Identity
- [ ] Check Application Insights connection in Azure Portal → Monitor → Logs
- [ ] Update `AI-102-AzureAIHub-Resources-Tracker.md` Section 1 with new resources

## Key Concepts Summary

| Concept | Details |
|---------|---------|
| Multi-service kind | `CognitiveServices` → single key + endpoint for Language, Vision, Speech, Translator |
| Container required params | Eula + **Billing** + ApiKey — missing any = container won't start |
| Container image path | `mcr.microsoft.com/azure-cognitive-services/{service}/{feature}` |
| VNet restriction | Configure on the **AI service resource** (not on the VNet side) |
| Private endpoint vs VNet rules | Private endpoint = VNet-only; VNet rules = whitelist VNets |
| Custom subdomain | Required for AAD token auth on AI services |
| regenerateKey Key2 | Resets secondary key only; Key1 = primary |
| Least privilege for keys | `Cognitive Services Contributor` role |
| Responsible AI: notify users | **Transparency** (NOT reliability) |
| Responsible AI: equitable results | Fairness + Inclusiveness |
| Responsible AI: voice access | Inclusiveness (Direct Line Speech) |
| Responsible AI: financial decisions | Accountability + Fairness = human review |
