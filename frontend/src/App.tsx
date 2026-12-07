type Gates = {
  mosaic_vector_search: string;
  deployment: string;
  notice: string;
};

type Delivery = {
  readiness: string;
  pod: { allocated_hours: number; capacity_hours: number; engineers: number };
};

export function App(props: { gates: Gates; delivery: Delivery }): JSX.Element {
  return (
    <main>
      <h1>Harborline FDE dashboard</h1>
      <p>{props.gates.notice}</p>
      <p>Vector Search: {props.gates.mosaic_vector_search}</p>
      <p>Deployment: {props.gates.deployment}</p>
      <p>
        Simulated {props.delivery.pod.engineers}-engineer pod hours{" "}
        {props.delivery.pod.allocated_hours}/{props.delivery.pod.capacity_hours}
      </p>
      <p>Readiness: {props.delivery.readiness}</p>
      <p>React dev server is not-run in the committed evidence.</p>
    </main>
  );
}
