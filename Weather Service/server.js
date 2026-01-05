const express = require('express');
const app = express();

app.use(express.json());

const locations = {
    "Corvallis, OR": "USOR0076:1:US",
    "Portland, OR": "USOR0275:1:US",
    "Seattle, WA": "USWA0396:1:US",
    "San Francisco, CA": "USCA0987:1:US",
    "New York, NY": "USNY0996:1:US"
};

app.post("/forecast", (req, res) => {
    const {city} = req.body;

    if (!city || !locations[city]) {
        return res.status(400).json({ error: "Forecast not available." });
    }

    const locationCode = locations[city];
    const url = `https://weather.com/weather/tenday/l/${locationCode}`;

    return res.json({ url });
});

const PORT = 3003
app.listen(PORT, () => {
    console.log(`Weather microservice now running on http://localhost:${PORT}`)
});