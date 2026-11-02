const width = 800;
const height = 400;

var dataset = [1, 2, 3, 4, 5, 6, 7, 8];

var svg = d3.selectAll("#content").append("svg").attr("width", width).attr("height", height);

// 1. Create the X scale (Horizontal positioning)
var xScale = d3
  .scaleBand()
  .domain(dataset.map((d, i) => i)) // Use index as the key
  .range([0, width])
  .padding(0.2); // This replaces "barSpacing"

// 2. Create the Y scale (Vertical sizing)
var yScale = d3
  .scaleLinear()
  .domain([0, d3.max(dataset)])
  .range([height, 0]); // Reversed so 0 is at the bottom

var barchart = svg
  .selectAll("rect")
  .data(dataset)
  .enter()
  .append("rect")

  // 1. Starting State (Bottom of the chart, 0 height)
  .attr("x", (d, i) => xScale(i))
  .attr("y", height)
  .attr("height", 0)
  .attr("width", xScale.bandwidth())
  .attr("fill", "steelblue")

  // 2. The Transition
  .transition()
  .duration(1000) // Animation lasts 800ms
  .ease(d3.easeElastic) // Adds a little "bounce" effect
  .delay((d, i) => i * 80) // Staggers the bars (one by one)

  // 3. Ending State (Final positions)
  .attr("y", (d) => yScale(d))
  .attr("height", (d) => height - yScale(d));
