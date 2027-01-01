/**
 * Shared sealed types for User Session.
 * Must stay in sync with the Pydantic models on the backend.
 * No `any`. Exhaustive enums.
 */

export const SessionStatus = {
  ACTIVE: "active",
  EXPIRED: "expired",
  REVOKED: "revoked",
  PENDING: "pending",
} as const;

export type SessionStatus = (typeof SessionStatus)[keyof typeof SessionStatus];

export interface UserSession {
  readonly user_id: string;
  readonly status: SessionStatus;
  readonly expires_at: string | null; // ISO datetime
  readonly last_activity: string | null;
  readonly roles: readonly string[];
}

export interface SessionResponse {
  readonly session: UserSession;
  readonly retrieved_at: string;
}
