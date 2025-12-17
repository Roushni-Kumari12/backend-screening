
---

# 5️⃣ ARCHITECTURE.md (1 Page)

```md
## Architecture Overview

### Schema Validation
- Schema defines expected fields and types.
- Data is validated strictly before rule execution.
- Computed fields are resolved using string templates.

### Rule Engine
- Declarative rules executed sequentially.
- Conditions evaluated using safe, limited eval context.
- Supports field-level validation.

### Computed Fields
- Resolved after base validation.
- Deterministic string interpolation using existing fields.

### Depth Guard
- Rule execution is capped at depth 5.
- Prevents infinite evaluation loops.
- Exceeding depth returns a controlled error.

### Determinism & Idempotency
- No external state.
- Same input always produces same output.
- No mutation of request payload.
