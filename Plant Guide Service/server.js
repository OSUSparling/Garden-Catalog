const express = require("express");
const axios = require("axios");

const app = express();
app.use(express.json());

app.post("/plant-link", async (req, res) => {
    const plantName = req.body.plant;

    if (!plantName) {
        return res.status(400).json({error: "Plant name required."});
    }

    const formatted = encodeURIComponent(plantName.trim().replace(/ /g, "_"));
    const url = `https://en.wikipedia.org/wiki/${formatted}`;

    try {
        const response = await axios.get(url, {
            headers: {
                'User-Agent': 'Mozilla/5.0 (compatible; PlantGuide/1.0; +http://yourapp.com)'
            }
        });
        
        if (response.status === 200) {
            return res.json({url});
        } else {
            throw new Error();
        }
        
    } catch (error) {
        return res.status(404).json({error: "Plant not found."})
    }
});

const PORT = 3002
app.listen(PORT, () => {
    console.log(`Plant guide microservice now running on http://localhost:${PORT}`)
});