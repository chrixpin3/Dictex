const express = require("express");
const path = require("path");
const app = express();
app.get("/", (req, res) => {
res.sendFile(path.join(__dirname, "simple.html"));
});
app.post("/test", (req, res) => {
    res.send("hello");
});
app.listen(5000,() => {
    console.log("server is running");
})      