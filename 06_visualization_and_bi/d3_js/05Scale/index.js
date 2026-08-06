const width = 640;
const height = 400;

var dataset = [1, 2, 3, 4, 5, 6, 7];

var svg = d3.select("#content").append("svg").attr("width", width).attr("height", height);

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
  .attr("x", function (d, i) {
    return xScale(i);
  }) // Position handled!
  .attr("y", function (d) {
    return yScale(d);
  }) // Position handled!
  .attr("width", xScale.bandwidth()) // Width handled!
  .attr("height", function (d) {
    return height - yScale(d);
  })
  .attr("fill", "#2c3e50");
