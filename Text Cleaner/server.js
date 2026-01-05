const express = require('express');
const app = express();

app.use(express.json());

// Available cleaning operations for request validation
const VALID_OPERATIONS = {
    trim: result => result.trim(),
    upper: result => result.toUpperCase(),
    lower: result => result.toLowerCase(),
    // find all repeated whitespace characters for entire string
    remove_extra_space: result => result.replace(/\s+/g, " ")
};

function cleanText(text, operations) {
   return operations.reduce((result, op) => {
    if (!VALID_OPERATIONS[op]) {
        throw new Error(`Invalid operation '${op}'. Valid operations: ${Object.keys(VALID_OPERATIONS).join(', ')}`);
    }
    return VALID_OPERATIONS[op](result);
}, text);
}

app.post('/clean-text', (req, res) => {
    const {text, operations} = req.body;

    if (!text || !operations) {
        return res.status(400).json({
            status: "error",
            message: "Both 'text' and 'operations' fields are required."
        });
    }

    for (const op of operations) {
        if (!Object.keys(VALID_OPERATIONS).includes(op)) {
            return res.status(400).json({
                status: "error",
                message: `Invalid operation '${op}'. Valid operations: ${Object.keys(VALID_OPERATIONS).join(', ')}`
            });
        }
    }

    try {
        // batch input handling
        if (Array.isArray(text)) {
            const results = text.map(t => cleanText(t, operations));
            return res.json({
                status: "success",
                result: results
            });
        }
        // single input handling
        const result = cleanText(text, operations);
        return res.json({
            status: "success",
            result: result
        });
    } catch (error) {
        return res.status(400).json({
            status: "error",
            message: error.message
        });
    }
});

const PORT = 5000
app.listen(PORT, () => {
    console.log(`Text cleaning microservice now running on http://localhost:${PORT}`)
});