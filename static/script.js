document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const resetBtn = document.getElementById('reset-btn');
    const predictBtn = document.getElementById('predict-btn');
    const btnText = predictBtn.querySelector('.btn-text');
    const spinner = predictBtn.querySelector('.spinner');
    
    const resultContainer = document.getElementById('result-container');
    const resultMessage = resultContainer.querySelector('.result-message');
    const errorContainer = document.getElementById('error-container');

    // Reset Form
    resetBtn.addEventListener('click', () => {
        form.reset();
        hideResults();
    });

    // Handle Submit
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // Hide previous results
        hideResults();

        // Get Form Data
        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());
        
        // Basic Validation (HTML5 covers most, but ensure values exist)
        for (let key in data) {
            if (data[key] === '' || data[key] === null) {
                showError("Please fill out all fields.");
                return;
            }
        }

        // Prepare UI for loading
        setLoading(true);

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const result = await response.json();

            if (result.success) {
                showPrediction(result.prediction);
            } else {
                showError(result.error || "An unknown error occurred.");
            }
        } catch (error) {
            console.error('Error during fetch:', error);
            showError("Failed to connect to the server. Please try again later.");
        } finally {
            setLoading(false);
        }
    });

    function setLoading(isLoading) {
        if (isLoading) {
            predictBtn.disabled = true;
            btnText.classList.add('hidden');
            spinner.classList.remove('hidden');
            spinner.style.display = 'block';
        } else {
            predictBtn.disabled = false;
            btnText.classList.remove('hidden');
            spinner.classList.add('hidden');
            spinner.style.display = 'none';
        }
    }

    function showPrediction(prediction) {
        resultContainer.className = 'result-card'; // Reset classes
        
        if (prediction === 1) {
            resultContainer.classList.add('high-risk');
            resultMessage.innerHTML = '❤️ High Risk of Heart Disease';
        } else {
            resultContainer.classList.add('low-risk');
            resultMessage.innerHTML = '💚 Low Risk of Heart Disease';
        }
        
        resultContainer.classList.remove('hidden');
    }

    function showError(message) {
        errorContainer.querySelector('p').textContent = message;
        errorContainer.classList.remove('hidden');
    }

    function hideResults() {
        resultContainer.classList.add('hidden');
        errorContainer.classList.add('hidden');
    }
});
