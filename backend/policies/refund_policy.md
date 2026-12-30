# ResolveDesk – Refund Policy

**Policy ID:** RDSK-POL-003  
**Version:** 1.0  
**Effective Date:** 1 January 2027  
**Department:** Customer Support

## 1. Purpose

This policy defines the eligibility checks, calculation rules, approval requirements, and handling procedures for customer refund requests.

## 2. Refund Eligibility

A refund request may be considered in situations such as:

- The customer received a damaged or defective product.
- The customer received an incorrect product.
- The order was canceled but payment was recorded.
- A delivery-related issue requires a refund review.
- Another valid issue is identified after investigation.

A refund is not automatically guaranteed when a customer submits a request. Each request must be reviewed against the available order information and applicable policies.

## 3. Required Verification

Before preparing a refund request, the support agent must:

1. Verify that the Order ID exists.
2. Confirm that the order belongs to the customer.
3. Retrieve the relevant order and payment information.
4. Check the order status and relevant support ticket.
5. Confirm the refund reason and requested amount.
6. Check whether a refund request already exists for the same issue.

Agents must not prepare a refund using unverified order or payment information.

## 4. Refund Amount Calculation

- The refund amount must be based on verified order transaction information.
- For this project, the default calculation uses the merchandise value of the relevant order items.
- Shipping charges are excluded unless a separately authorized exception applies.
- The refund amount must not exceed the verified eligible amount.
- If the available transaction information is incomplete or inconsistent, the request must be escalated.

All monetary amounts in the ResolveDesk project are represented in Brazilian Real (BRL).

## 5. Approval Threshold

The default supervisor approval threshold is **R$ 200.00**.

- Refund requests of R$ 200.00 or less may follow the standard approval workflow.
- Refund requests above R$ 200.00 require explicit supervisor approval.
- The threshold must be configurable through application settings rather than hardcoded into business logic.
- Agents may prepare refund drafts but cannot approve their own requests.

**Important:** All refund requests must remain in a pending state until the applicable approval process is completed.

## 6. Refund Request Status

The system must use the following statuses:

- **Draft:** The agent is preparing the refund request.
- **Pending:** The request has been submitted for review.
- **Approved:** An authorized supervisor has approved the request.
- **Rejected:** An authorized supervisor has rejected the request.
- **Processed:** The refund has been marked as completed in the simulated workflow.

A request must not be marked as Approved or Processed without the corresponding authorized action.

## 7. Supervisor Responsibilities

Supervisors must:

1. Review the associated support ticket.
2. Verify the order and refund amount.
3. Check the stated refund reason.
4. Review supporting evidence when applicable.
5. Approve or reject the request.
6. Record the reviewer and review timestamp.

The system must maintain an audit trail of supervisor decisions.

## 8. Agent Restrictions

Agents must not:

- Approve their own refund requests.
- Bypass the configured approval threshold.
- Modify verified transaction amounts to obtain approval.
- Promise that a refund has been processed while it remains pending.
- Create duplicate refund requests for the same issue without justification.

## 9. Missing Information and Escalation

Escalate a refund request when:

- Payment information is unavailable.
- The requested amount differs from the verified eligible amount.
- The order or ticket information is inconsistent.
- A duplicate refund request is suspected.
- The case requires an exception to the standard policy.

## 10. Customer Communication

Agents should explain the current refund request status clearly and professionally.

A pending request must be described as awaiting review. Agents must not guarantee approval or a specific processing date.

**End of Policy – RDSK-POL-003**
