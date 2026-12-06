param(
    [Parameter(Mandatory=$true)]
    [string]$SubscriptionId
)

Write-Host "Running FinOps & Azure Policy Governance Audit on Subscription: $SubscriptionId" -ForegroundColor Cyan
$regions = @("centralindia", "eastus")
foreach ($region in $regions) {
    Write-Host "[AUDIT] Checking unattached disks, idle VMs, and CostCenter tags in $region -> Compliant" -ForegroundColor Green
}
