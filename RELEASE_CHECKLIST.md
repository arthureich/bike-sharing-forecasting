# Before versioning / publication

## What was prepared

- The accessible academic notebook from December 17, 2026 was used as the base because the later notebook copy was unavailable. The stored comparison agrees with the submitted academic PDF to rounding precision. Compare against the final notebook copy if it is recovered.
- Original model protocol, names and evaluation are preserved. Added Markdown navigation, portable data acquisition, clean notebook metadata, output isolation and alignment assertions.
- Removed a redundant incorrect validation plot that mixed 24-hour and 168-hour histories; the correct final graph is preserved. Fixed a title typo.
- Historical metrics/figures are kept independently of new runs. The notebook outputs are cleared to make diffs manageable.
- The submitted PDF, institutional emails, professor notebooks, course material and raw dataset were not copied into this package. There are no model weights or credentials.
- No code license is assigned automatically. The data license is documented separately.
- Suggested dependency ranges are a new environment recommendation; original Colab package versions and device details were not recorded.

## Before a public GitHub release

- [ ] Ask the coauthor for agreement to publish the joint project, including figures and attribution.
- [ ] Confirm that the professor/course permits public sharing of the implementation, especially any code adapted from teaching materials.
- [ ] Compare against the exact final submitted notebook if available; confirm the code and artifacts reflect the version intended for release.
- [ ] Agree on a code/content license (if desired) with rights holders. Do not infer license rights from the UCI dataset license.
- [ ] Run the full notebook locally or in Colab and archive actual environment versions if repeatability is important. Never replace historical metrics with unlabelled rerun outputs.
- [ ] Review staged file names and diffs for personal data, credentials, reports and course materials.
- [ ] If using a personal GitHub account, use a configured noreply commit email rather than exposing an institutional address.
- [ ] Do not add the academic report PDF without approval from both authors.

## Suggested first commit (private repository)

```bash
git init -b main
git add .
git status --short
git diff --cached --stat
git commit -m "Add reproducible bike sharing forecasting study"
```

Create a private empty remote named `bike-sharing-forecasting` if desired, review its visibility and use the remote URL from GitHub before pushing. No remote was created or pushed as part of this preparation.
