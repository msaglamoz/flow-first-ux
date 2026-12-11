# Release checklist

1. Review version, changelog, license, platform instructions and CI of the exact commit. Release only as evaluation/prerelease until external tests and independent review are complete.
2. Protect main: require pull requests, required CI checks for each supported matrix job, restrict force pushes/deletions, require review; do not claim enforcement until verified in repository settings.
3. Enable private vulnerability reporting, configure topics and social preview if not already set.
4. Create a version tag and prerelease on the exact tested commit. Attach a ZIP with flow-first-ux/ root and SHA-256. If automation is unavailable, use GitHub Releases UI.
5. Run Antigravity, Claude Code, Codex and other target host installation + invocation on a clean environment. Run evals with and without skill, record exact inputs, model, revision, results and independent assessment. Device and user tests are distinct. No production-readiness claim until required evidence and approvals exist.
