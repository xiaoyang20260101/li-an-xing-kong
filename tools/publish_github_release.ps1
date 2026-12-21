# Publish a GitHub Release with the GitHub CLI (gh).
# Install gh first: https://cli.github.com/
# Example:
#   .\tools\publish_github_release.ps1 -Repo YOUR_GITHUB_NAME/YOUR_REPO -Version 0.1.0 -Out release-out
param(
  [Parameter(Mandatory=$true)][string]$Repo,
  [Parameter(Mandatory=$true)][string]$Version,
  [string]$Out = "release-out"
)

$tag = "v$Version"
$files = Get-ChildItem -Path $Out -File | ForEach-Object { $_.FullName }
if (-not $files) { throw "No release files found in $Out" }

gh release create $tag @files --repo $Repo --title "LiAnXingKong $Version" --notes "PC client $Version. Download all parts, verify SHA-256, then join them in order."
