# CardinalHQ Helm Charts

This repository is for helm charts for CardinalHQ products.

See the individual charts for details on how to use and install them.

## Publishing

Run `make publish` at the repository root to publish all charts to public ECR.
cardinal-gateway, LakeRunner and Maestro also publish the same archives to GHCR.
To publish just one of them, run `make -C cardinal-gateway publish`,
`make -C lakerunner publish` or `make -C maestro publish`.

Log in to both registries first. Use a GitHub token with permission to write
packages in the CardinalHQ organization.

```sh
aws ecr-public get-login-password --region us-east-1 | helm registry login public.ecr.aws --username AWS --password-stdin
printf '%s' "$GHCR_TOKEN" | helm registry login ghcr.io --username "$GITHUB_USER" --password-stdin
```

The GHCR references use the chart version from `Chart.yaml` as the tag.

- `oci://ghcr.io/cardinalhq/charts/cardinal-gateway`
- `oci://ghcr.io/cardinalhq/charts/lakerunner`
- `oci://ghcr.io/cardinalhq/charts/maestro`
