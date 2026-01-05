const express = require("express");
const fs = require("fs");
const path = require("path");
const app = express();

app.use(express.json());

app.post("/export", (req, res) => {
    try{
        const catalog = req.body.catalog;

        if (!Array.isArray(catalog)) {
            return res.status(400).json({
                status: "error",
                message: "Catalog must be an array."
            });
        }

        const outputText = catalog
        .map(plant => `${plant.name} | ID: ${plant.id}`)
        .join("\n");

        const filePath = path.join(
            "C:\\Users\\greys\\Downloads\\school\\CS361\\Garden Catalog",
            "catalog_export.txt"
        );

        fs.writeFile(filePath, outputText, (err) => {
            if (err){
                console.error("file write failed:", err);
                return res.status(500).json({
                    status: "error",
                    message: "Failed to write export file."
                });
            }

            res.json({
                status: "success",
                message: "Catalog exported successfully."
            });
        });
    } catch (error) {
        console.error("Error:", error);

        res.status(400).json({
            status: "error",
            message: "Invalid catalog data."
        });
    }
});

const PORT = 3001;
app.listen(PORT, () => {
    console.log(`Export microservice running at http://localhost:${PORT}`);
});