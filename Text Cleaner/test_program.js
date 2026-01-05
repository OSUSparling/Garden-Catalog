const axios = require('axios')

// Single input test
const single_test = async () => {
    const single_data = {
        text: " hello world! ",
        operations: ["trim", "upper"]
    };

    const response = await axios.post('http://localhost:5000/clean-text', single_data);
    console.log("Single Test Response:", response.data);
};

// Batch input test
const batch_test = async () => {
    const batch_data = {
        "text": [
         " hello world! ",
         "LOWERCASE",
         "extra    space"
        ],
        operations: ["trim", "lower", "remove_extra_space"]
    };

    const response = await axios.post('http://localhost:5000/clean-text', batch_data);
    console.log("Batch Test Response:", response.data);
};

single_test();
batch_test();