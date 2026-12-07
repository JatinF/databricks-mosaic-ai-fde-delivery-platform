import { App } from "./App";

export const LAB_NOTICE = "SYNTHETIC_MOSAIC_NOT_A_DATABRICKS_CUSTOMER";

export function demo(): JSX.Element {
  return (
    <App
      gates={{
        mosaic_vector_search: "not-run",
        deployment: "NO-GO",
        notice: LAB_NOTICE,
      }}
      delivery={{
        readiness: "NO-GO",
        pod: { allocated_hours: 18, capacity_hours: 40, engineers: 3 },
      }}
    />
  );
}
