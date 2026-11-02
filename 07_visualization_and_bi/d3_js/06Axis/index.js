const width = 640;
const height = 400;
const margin = { top: 20, right: 20, bottom: 30, left: 40 }; // 1. Add margins

var dataset = [1.3, 2.5, 3.1, 4.9, 5.5, 6.3, 7.5];

var svg = d3.select("#content").append("svg").attr("width", width).attr("height", height);

// Adjust scales to fit within margins
var xScale = d3
  .scaleBand()
  .domain(dataset.map((d, i) => i))
  .range([margin.left, width - margin.right]) // Use margins here
  .padding(0.2);

var yScale = d3
  .scaleLinear()
  .domain([0, d3.max(dataset)])
  .range([height - margin.bottom, margin.top]); // Use margins here

// 2. Draw the Bars
svg
  .selectAll("rect")
  .data(dataset)
  .enter()
  .append("rect")
  .attr("x", (d, i) => xScale(i))
  .attr("y", (d) => yScale(d))
  .attr("width", xScale.bandwidth())
  .attr("height", (d) => height - margin.bottom - yScale(d))
  .attr("fill", "#2c3e50");

// 3. Add X Axis
svg
  .append("g")
  .attr("transform", `translate(0, ${height - margin.bottom})`)
  .call(d3.axisBottom(xScale));

// 4. Add Y Axis
svg.append("g").attr("transform", `translate(${margin.left}, 0)`).call(d3.axisLeft(yScale));

// 5. Add Data Label
svg
  .selectAll(".bar-label")
  .data(dataset)
  .enter()
  .append("text")
  .text((d) => `${d}`)
  .attr("x", (d, i) => xScale(i) + xScale.bandwidth() / 2)
  .attr("y", (d) => yScale(d) - 5)
  .attr("text-anchor", "middle")
  .attr("font-family", "sans-serif")
  .attr("font-size", "12px")
  .attr("fill", "black");
