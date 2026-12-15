# EnterpriseHub

**Requirements engineering · Python · Multi-tenant business software**

EnterpriseHub explores how to define and verify permissions, business rules and workflows before implementing a multi-tenant application. The working software in this repository is a documentation validator. The SaaS application is in the design phase.

## Review path

1. Read the [project scope](docs/requirements/project-scope.md) and [user stories](docs/requirements/user-stories.md).
2. Compare the [specification](docs/requirements/SRS.md) with the [role and permission matrix](docs/requirements/role-permission-matrix.md).
3. Follow the [traceability matrix](docs/requirements/traceability-matrix.md) to the [acceptance criteria](docs/requirements/acceptance-criteria.md).
4. Review the [open design decisions](docs/requirements/open-design-decisions.md) before changing a workflow.

## Automated checks

Run `python scripts/validate_requirements.py` from the repository root with Python 3. The script uses the standard library.

The current baseline has **177 unique identifiers** across 50 functional requirements, 25 non-functional requirements, 10 business rules, 12 access-control entries, 30 user stories and 50 acceptance criteria.

The [validator](scripts/validate_requirements.py) checks identifier consistency and references. It exits with status 1 on validation errors, so it can run in a CI job.
