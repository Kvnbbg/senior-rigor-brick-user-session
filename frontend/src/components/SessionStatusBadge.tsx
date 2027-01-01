import type { UserSession, SessionStatus } from "../types/session";

interface SessionStatusBadgeProps {
  readonly session: UserSession;
  readonly className?: string;
}

const STATUS_STYLES: Record<SessionStatus, string> = {
  active: "bg-emerald-100 text-emerald-800 border-emerald-300",
  expired: "bg-amber-100 text-amber-800 border-amber-300",
  revoked: "bg-red-100 text-red-800 border-red-300",
  pending: "bg-slate-100 text-slate-700 border-slate-300",
};

const STATUS_LABELS: Record<SessionStatus, string> = {
  active: "Active",
  expired: "Expired",
  revoked: "Revoked",
  pending: "Pending",
};

/**
 * Pure presentational component.
 * Props are sealed (readonly). Exhaustive status mapping – TypeScript
 * will fail the build if a new status is added without updating the maps.
 */
export function SessionStatusBadge({
  session,
  className = "",
}: SessionStatusBadgeProps): JSX.Element {
  const style = STATUS_STYLES[session.status];
  const label = STATUS_LABELS[session.status];

  return (
    <div
      className={`inline-flex items-center gap-2 rounded-full border px-3 py-1 text-sm font-medium ${style} ${className}`}
      role="status"
      aria-label={`Session status: ${label}`}
    >
      <span className="h-2 w-2 rounded-full bg-current" />
      <span>{label}</span>
      {session.roles.length > 0 && (
        <span className="text-xs opacity-75">
          ({session.roles.join(", ")})
        </span>
      )}
    </div>
  );
}
