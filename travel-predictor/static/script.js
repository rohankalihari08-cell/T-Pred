document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('travelForm');
    const budgetSlider = document.getElementById('budget');
    const budgetValue = document.getElementById('budgetValue');
    const results = document.getElementById('results');
    const destinationsList = document.getElementById('destinationsList');
    const loading = document.getElementById('loading');

    // Update budget value
    budgetSlider.addEventListener('input', function() {
        budgetValue.textContent = '$' + this.value;
    });

    // Form submission
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const formData = {
            budget: budgetSlider.value,
            travelers: document.getElementById('travelers').value,
            duration: document.getElementById('duration').value,
            season: document.getElementById('season').value,
            travel_style: document.getElementById('travelStyle').value,
            interests: document.getElementById('interests').value
        };

        // Show loading
        loading.style.display = 'flex';
        results.style.display = 'none';

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });

            const data = await response.json();

            if (data.success) {
                displayResults(data.destinations);
            } else {
                alert('Prediction failed: ' + data.error);
            }
        } catch (error) {
            alert('Error: ' + error.message);
        } finally {
            loading.style.display = 'none';
        }
    });

    function displayResults(destinations) {
        destinationsList.innerHTML = '';
        
        destinations.forEach((destination, index) => {
            const card = document.createElement('div');
            card.className = 'destination-card';
            card.innerHTML = `
                <i class="fas fa-map-marker-alt"></i>
                <h3>${destination}</h3>
                <p>Recommendation #${index + 1}</p>
            `;
            destinationsList.appendChild(card);
        });
        
        results.style.display = 'block';
        results.scrollIntoView({ behavior: 'smooth' });
    }
});