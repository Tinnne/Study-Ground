d3.select();

d3.select("h1").style("color", "red").attr("class", "heading").text("Updated Title");

d3.select("body").append("p").text("first paragraph");

d3.selectAll("p").style("color", "blue");
