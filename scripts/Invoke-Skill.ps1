<#
.SYNOPSIS
PowerShell runner for standalone skill repository pro-youtube-creator-channel-system.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pro-youtube-creator-channel-system'
)

$ErrorActionPreference = 'Stop'
$SkillId = '491'
$SkillSlug = 'pro-youtube-creator-channel-system'
$RepoUrl = 'https://github.com/vbc-official/pro-youtube-creator-channel-system.git'

$RequiredInputs = @(
    @{ Field = 'Channel Niche & Viewer Avatar'; Detail = 'Core topic area, target audience skill level, and channel goal (ads, sponsorships, product funnel).' },
    @{ Field = 'Publishing Cadence & Hours'; Detail = 'Realistic upload frequency (e.g., 1x/week or 2x/month) and weekly production hours.' },
    @{ Field = 'Current Bottlenecks & Metrics'; Detail = 'Biggest slowdowns (scripting, editing, thumbnails) and current CTR / Average View Duration if available.' },
    @{ Field = 'Gear & Team Setup'; Detail = 'Solo creator vs. outsourced editor/thumbnail designer.' }
)
$Checklist = @(
    'Title & Thumbnail Packaging scorecard and pre-flight checklist.',
    'High-retention video script template (Hook, Re-hooks, Payoff, CTA).',
    'End-to-end production pipeline stages and batching schedule.',
    'Post-publish 48-hour diagnostic and monthly outlier review sheet.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Repeatable YouTube Packaging, Title/Thumbnail, and Production Workflows'
            Category = 'Career, Productivity & Creator'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
