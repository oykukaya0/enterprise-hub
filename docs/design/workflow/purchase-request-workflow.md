
# EnterpriseHub - Purchase Request Workflow Design

## Document Information

| Field | Value |
|---|---|
| Project | EnterpriseHub |
| Version | 1.0 |
| Author | Öykü Kaya |
| Date | 2026-12-20 |
| Status | Draft |
| Related Decisions | DD-001, DD-002, DD-003, DD-004 |

## 1. Purpose

This document defines the purchase request lifecycle,
approval rules, cancellation conditions, and
workflow transition requirements for the
EnterpriseHub MVP.

## 2. Workflow Participants

- Employee
- Department Manager
- Finance Manager
- Procurement Officer
- Organization Admin

Each participant shall operate within authorized
tenant and organizational boundaries.

## 3. Financial Approval Threshold

Each organization shall have a configurable
financial approval threshold.

The default threshold shall be 50,000 TRY.

All monetary amounts in the initial MVP shall
be expressed in TRY.

Purchase requests below the configured threshold
require departmental approval only.

Purchase requests equal to or greater than the
configured threshold require both departmental
and financial approval.

The applicable threshold shall be recorded when
the request is submitted.

Subsequent threshold changes shall not modify
approval requirements for previously submitted
requests.

## 4. Purchase Request Creation

Authorized organization users may create
purchase requests.

Each request shall contain:

- Requester identifier
- Organization identifier
- Department identifier
- Request description
- Request items
- Quantities
- Estimated unit costs
- Currency
- Total estimated cost
- Creation timestamp
- Current status

The backend shall calculate and validate the
total estimated cost.

New purchase requests shall be created
with Draft status.

## 5. Approval Workflow

### 5.1 Request Submission

Before submission, the system shall:

- Validate request ownership.
- Validate tenant membership.
- Validate the request information.
- Validate the department assignment.
- Determine required approval steps.
- Verify that eligible approvers exist.

A valid submitted request shall transition to
PendingDepartmentApproval.

### 5.2 Department Approval

An eligible Department Manager shall review
the submitted request.

If the request is rejected, its status shall
transition to Rejected.

If the request is approved:

- Requests below the financial threshold shall
  transition to Approved.
- Requests equal to or above the financial threshold
  shall transition to PendingFinancialApproval.

### 5.3 Financial Approval

An eligible Finance Manager shall review
requests requiring financial approval.

If approved, the request shall transition
to Approved.

If rejected, the request shall transition
to Rejected.

### 5.4 Procurement Processing

An authorized Procurement Officer may start
processing a fully approved request.

The request shall transition from Approved
to InProcurement.

When procurement processing is completed,
the request shall transition to Completed.

## 6. Alternative Approval Routing

Users shall not approve their own purchase requests.

When the requester is a Department Manager,
another eligible manager assigned to the same
department shall be selected.

When the requester is a Finance Manager,
another eligible finance manager within the
same tenant shall be selected if financial
approval is required.

Every approval step shall have an eligible
approver before request submission.

If no eligible approver exists, the system
shall reject the submission and provide a
meaningful error message.

If an assigned approver becomes unavailable
after submission, the request shall remain
in its current pending state until another
eligible approver is assigned.

Required approval steps shall not be bypassed.

## 7. Request Statuses

| Status | Description |
|---|---|
| Draft | Request created but not submitted |
| PendingDepartmentApproval | Awaiting departmental decision |
| PendingFinancialApproval | Awaiting financial decision |
| Approved | All required approvals completed |
| InProcurement | Procurement processing started |
| Completed | Procurement processing completed |
| Rejected | Request rejected during approval |
| Cancelled | Request cancelled by its owner |

## 8. Valid State Transitions

| Current State | Action | Next State |
|---|---|---|
| Draft | Submit | PendingDepartmentApproval |
| Draft | Cancel | Cancelled |
| PendingDepartmentApproval | Approve below threshold | Approved |
| PendingDepartmentApproval | Approve at or above threshold | PendingFinancialApproval |
| PendingDepartmentApproval | Reject | Rejected |
| PendingDepartmentApproval | Cancel before decision | Cancelled |
| PendingFinancialApproval | Approve | Approved |
| PendingFinancialApproval | Reject | Rejected |
| Approved | Start procurement | InProcurement |
| InProcurement | Complete procurement | Completed |

All other state transitions shall be rejected.

## 9. Cancellation Rules

Request owners may cancel their own requests
while in Draft status.

Request owners may also cancel requests awaiting
departmental approval if no approval decision
has been recorded.

Cancellation shall not be permitted after
departmental approval.

Rejected, Cancelled, and Completed requests
shall be terminal states in the MVP.

## 10. Security and Authorization

- Every protected action shall be authorized
  on the backend.
- Cross-tenant operations shall be denied.
- Approvers shall have the appropriate role
  and organizational assignment.
- Self-approval shall be prevented.
- Duplicate approval actions shall be prevented.
- Unauthorized state transitions shall be denied.
- Submitted request information shall not be
  modified by the requester.

## 11. Transactional Consistency

Approval decisions and purchase request status
changes shall be persisted atomically.

Required audit records shall be persisted
within the same transaction for critical
workflow operations.

Concurrent actions shall not produce duplicate
approval records or conflicting state transitions.

## 12. Audit Logging

The system shall record:

- Request creation
- Request submission
- Approval decisions
- Rejection decisions
- Approver reassignment
- Request cancellation
- Procurement processing start
- Procurement processing completion

Each audit record shall include the actor,
action, timestamp, organization context,
and relevant request identifier.

## 13. Related Requirements

- FR-020 - FR-032
- FR-039 - FR-043
- BR-001 - BR-010
- ACL-004 - ACL-007
- AC-022 - AC-039

## 14. Required Documentation Updates

The following documents shall be reviewed
and updated before implementation:

- SRS.md
- role-permission-matrix.md
- user-stories.md
- acceptance-criteria.md
- traceability-matrix.md
- open-design-decisions.md

The financial threshold, alternative routing,
cancellation rules, procurement states, and
approver assignment model shall be reflected
in the affected requirements.

## 15. Design Status

The initial workflow rules have been proposed.

Final approval requires consistency review,
UML Activity Diagram, UML State Machine Diagram,
and updates to the affected requirements.
