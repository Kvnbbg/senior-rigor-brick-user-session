# Senior Rigor Brick – User Session Status

**Objective:** Replace disposable "vibe coding" with senior architectural rigor.

Isolated functional brick:
- Backend: FastAPI + Pydantic v2 with **sealed** models (`extra='forbid'`, `frozen=True`)
- Frontend: React + TypeScript + Tailwind – strictly typed, exhaustive enums, no `any`

## Architecture choices

- **Sealed data models**: Unexpected fields are rejected at the boundary. Models are frozen (immutable).
- **Thin orchestration**: FastAPI endpoints only call pure service functions.
- **Exhaustive mapping**: Frontend status styles/labels are `Record<SessionStatus, string>` – TypeScript fails the build if a new status is added without updating both maps.
- **Pure functions**: Service layer is deterministic and easily unit-tested.
- **No `any` / no loose strings**: Status is an enum on both sides.

## Tests

Backend (Pytest) – **7/7 passed**:

```bash
cd backend && pytest ../tests -v
```

All tests green before any commit.

## Endpoints

- `GET /health`
- `GET /session/{user_id}` → `SessionResponse` (sealed)

Demo users: `admin-kevin`, `guest`, `expired-user`.

## Frontend

```tsx
import { SessionStatusBadge } from "./components/SessionStatusBadge";

<SessionStatusBadge session={sessionFromApi} />
```

## Proof of tests

```
tests/test_service.py::test_active_session_is_sealed_and_frozen PASSED
tests/test_service.py::test_extra_fields_are_rejected PASSED
tests/test_service.py::test_roles_are_normalized PASSED
tests/test_service.py::test_expired_user PASSED
tests/test_service.py::test_unknown_user_raises PASSED
tests/test_service.py::test_empty_user_id_raises PASSED
tests/test_service.py::test_guest_pending PASSED

============================== 7 passed in 8.48s ===============================
```
