
# EnterpriseHub - Role Permission Matrix

## Document Information

| Field | Value |
|---|---|
| Version | 1.0 |
| Author | Öykü Kaya |
| Date | 2026-12-06 |
| Status | Draft |

## 1. Purpose

This document defines the authorization model,
user roles, permission boundaries, and tenant-level
access restrictions of EnterpriseHub.

## 2. Authorization Model

EnterpriseHub shall implement Role-Based Access
Control (RBAC) with tenant-level data isolation.

All authorization decisions shall be enforced
on the backend.

Frontend restrictions shall not be considered
a substitute for backend authorization.

## 3. User Roles

| Role ID | Role |
|---|---|
| R-001 | Super Admin |
| R-002 | Organization Admin |
| R-003 | Department Manager |
| R-004 | Finance Manager |
| R-005 | Procurement Officer |
| R-006 | Employee |

## 4. Permission Matrix

| Permission | Super Admin | Org Admin | Manager | Finance | Procurement | Employee |
|---|---|---|---|---|---|---|
| Manage platform organizations | Yes | No | No | No | No | No |
| Manage organization settings | No | Yes | No | No | No | No |
| Manage employees | No | Yes | No | No | No | No |
| Manage departments | No | Yes | No | No | No | No |
| Assign roles | No | Yes | No | No | No | No |
| Create purchase requests | No | Yes | Yes | Yes | Yes | Yes |
| View own requests | No | Yes | Yes | Yes | Yes | Yes |
| Approve department requests | No | No | Yes | No | No | No |
| Approve financial requests | No | No | No | Yes | No | No |
| Process approved purchases | No | No | No | No | Yes | No |
| View organization analytics | No | Yes | No | Yes | No | No |
| View department analytics | No | Yes | Yes | No | No | No |
| View organization audit logs | No | Yes | No | No | No | No |
| Manage own profile | Yes | Yes | Yes | Yes | Yes | Yes |

## 5. Access Control Rules

- ACL-001: Access shall be denied by default.
- ACL-002: Users shall only access authorized
  organization resources.
- ACL-003: Permissions shall be validated on every
  protected API request.
- ACL-004: Users shall not approve their own
  purchase requests.
- ACL-005: Department managers shall only approve
  requests within their assigned departments.
- ACL-006: Financial approval shall be limited
  to authorized finance managers.
- ACL-007: Procurement officers shall only process
  fully approved purchase requests.
- ACL-008: Deactivated accounts shall not access
  protected resources.
- ACL-009: Role changes shall be recorded in
  audit logs.
- ACL-010: Platform administrators shall not have
  implicit access to tenant operational data.
- ACL-011: Organization administrators shall not
  assign platform-level administrative roles.
- ACL-012: Tenant membership shall be validated
  before accessing organization resources.

## 6. Security Principles

- Principle of Least Privilege
- Deny by Default
- Separation of Duties
- Defense in Depth
- Server-Side Authorization
- Tenant-Level Data Isolation

## 7. Related Requirements

- FR-004
- FR-005
- FR-008
- FR-016
- FR-027
- FR-028
- FR-032
- NFR-003
- BR-001
- BR-002
- BR-005

## 8. Planned Verification

- Role-based authorization tests
- Cross-tenant access tests
- Unauthorized API access tests
- Privilege escalation tests
- Self-approval prevention tests
- Deactivated account access tests
