# Entity Relationship (ER) Diagram

## Entities

### User

| Field | Type |
|-------|------|
| id (PK) | Integer |
| name | String |
| withdrawable_balance | Float |
| last_withdrawal | DateTime |

---

### Sale

| Field | Type |
|-------|------|
| id (PK) | Integer |
| user_id (FK) | Integer |
| brand | String |
| earning | Float |
| status | Pending / Approved / Rejected |
| advance_paid | Boolean |
| advance_amount | Float |
| created_at | DateTime |

---

### Payout

| Field | Type |
|-------|------|
| id (PK) | Integer |
| user_id (FK) | Integer |
| sale_id (FK) | Integer |
| amount | Float |
| payout_type | Advance / Final / Withdrawal / Adjustment |
| status | Pending / Success / Failed |
| created_at | DateTime |

---

## Relationships

```text
                 User
                   │
        ┌──────────┴──────────┐
        │                     │
      1 │                     │ 1
        │                     │
        ▼                     ▼
     Many Sale          Many Payout
        │
      1 │
        │
        ▼
    Many Payout
```

### Relationship Summary

- One **User** can have multiple **Sales**.
- One **User** can have multiple **Payouts**.
- One **Sale** can generate multiple **Payouts** (Advance, Final, Adjustment).