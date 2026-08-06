// 1. Define your dimensions and projection
const width = 800;
const height = 500;

const projection = d3
  .geoOrthographic()
  .scale(245)
  .translate([width / 2, height / 2])
  .clipAngle(90);

// 2. Setup Canvas instead of DOM.context2d
const canvas = d3
  .select("body")
  .append("canvas")
  .attr("width", width)
  .attr("height", height)
  .node();

const context = canvas.getContext("2d");
const path = d3.geoPath(projection, context);

// 3. Define the Sphere (the globe boundary)
const sphere = { type: "Sphere" };

function render(land) {
  context.clearRect(0, 0, width, height);

  // Draw water
  context.beginPath();
  path(sphere);
  context.fillStyle = "#fff";
  context.fill();

  // Draw land
  context.beginPath();
  path(land);
  context.fillStyle = "#000";
  context.fill();

  // Draw outline
  context.beginPath();
  path(sphere);
  context.stroke();
}

// 4. Updated Drag Function for standard JS
function drag(projection, land110, land50) {
  let v0, q0, r0;

  function dragstarted(event) {
    // Standard d3-drag uses event.x/y
    v0 = versor.cartesian(projection.invert([event.x, event.y]));
    q0 = versor((r0 = projection.rotate()));
  }

  function dragged(event) {
    const v1 = versor.cartesian(projection.rotate(r0).invert([event.x, event.y]));
    const delta = versor.delta(v0, v1);
    let q1 = versor.multiply(q0, delta);

    projection.rotate(versor.rotation(q1));
    render(land110); // Render low-res during drag for performance
  }

  function dragended() {
    render(land50); // Render high-res when finished
  }

  return d3.drag().on("start", dragstarted).on("drag", dragged).on("end", dragended);
}

// 5. Load your TopoJSON data
// Replace these URLs with your actual data sources
Promise.all([
  d3.json("https://cdn.jsdelivr.net/npm/world-atlas@2/land-110m.json"),
  d3.json("https://cdn.jsdelivr.net/npm/world-atlas@2/land-50m.json"),
]).then(([world110, world50]) => {
  const land110 = topojson.feature(world110, world110.objects.land);
  const land50 = topojson.feature(world50, world50.objects.land);

  // Initialize
  render(land50);

  // Apply drag
  d3.select(canvas).call(drag(projection, land110, land50));
});
