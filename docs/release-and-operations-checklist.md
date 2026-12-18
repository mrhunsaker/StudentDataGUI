# Release and operations checklist

Use this checklist before deploying a new version or changing the runtime environment.

## Pre-deployment

- [ ] Review the release diff and confirm that no runtime database, roster, exports, logs, screenshots, or backups are included.
- [ ] Confirm that all example and test data are synthetic.
- [ ] Review dependency changes in `requirements.txt` and `pyproject.toml`.
- [ ] Review schema changes and provide a tested migration if an existing database needs modification.
- [ ] Run the automated test suite.
- [ ] Build the container image.
- [ ] Build the documentation and inspect Mermaid diagrams and links.
- [ ] Review the release notes and known limitations.

## Data protection

- [ ] Confirm the intended `APP_HOME` path.
- [ ] Confirm the host bind mount points to the expected directory.
- [ ] Stop the application before taking a consistent backup.
- [ ] Back up the database, generated artifacts, and logs to protected storage.
- [ ] Verify the backup and test restore procedures.
- [ ] Confirm network access is restricted to authorized users.
- [ ] Confirm the deployment boundary provides authentication and TLS if remote access is required.
- [ ] Confirm retention and deletion requirements.

## Deployment

- [ ] Pull or check out the intended release.
- [ ] Verify the container engine and Compose provider.
- [ ] Build the image using the repository's supported configuration.
- [ ] Start the service.
- [ ] Check container health and logs.
- [ ] Open the application and test the homepage and representative feature routes.
- [ ] Verify the expected database path and data continuity.
- [ ] Verify an approved synthetic session can be saved and retrieved.
- [ ] Verify generated artifacts where the feature supports them.

## Post-deployment

- [ ] Confirm application behavior with representative staff workflows.
- [ ] Test keyboard navigation and screen-reader interaction.
- [ ] Check error logs for startup or persistence failures.
- [ ] Confirm the backup remains available until deployment validation is complete.
- [ ] Record the deployed version and any operational deviations.

## Rollback

1. Stop the new service.
2. Preserve logs and diagnostic details.
3. Restore the prior application image/source version.
4. Restore a database backup only if a schema/data rollback is required and the restore plan has been tested.
5. Verify records and representative workflows.
6. Keep the failed deployment's data copy until investigation is complete.

A code rollback does not necessarily roll back a database schema or filesystem exports. Treat each persistence channel explicitly.
