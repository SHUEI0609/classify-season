document.addEventListener('DOMContentLoaded', () => {
    const wordInput = document.getElementById('wordInput');
    const predictBtn = document.getElementById('predictBtn');
    const resultContainer = document.getElementById('resultContainer');
    const seasonResult = document.getElementById('seasonResult');
    const confidenceBar = document.getElementById('confidenceBar');
    const confidenceText = document.getElementById('confidenceText');
    const background = document.getElementById('background');

    const seasonConfig = {
        'Spring': { class: 'bg-spring', text: '春', colorClass: 'text-spring' },
        'Summer': { class: 'bg-summer', text: '夏', colorClass: 'text-summer' },
        'Autumn': { class: 'bg-autumn', text: '秋', colorClass: 'text-autumn' },
        'Winter': { class: 'bg-winter', text: '冬', colorClass: 'text-winter' }
    };

    predictBtn.addEventListener('click', async () => {
        const word = wordInput.value.trim();
        if (!word) return;

        // Button Animation State
        predictBtn.disabled = true;
        predictBtn.querySelector('span').textContent = '鑑定中...';

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text: word }),
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();
            displayResult(data);

        } catch (error) {
            console.error('Error:', error);
            alert('鑑定に失敗しました。もう一度お試しください。');
        } finally {
            predictBtn.disabled = false;
            predictBtn.querySelector('span').textContent = '鑑定する';
        }
    });

    function displayResult(data) {
        // Reset classes
        background.className = 'background-container';
        seasonResult.className = 'season-text';

        const season = data.season; // Expecting "Spring", "Summer", "Autumn", "Winter"
        const config = seasonConfig[season] || { class: '', text: season, colorClass: '' };

        // Apply Season Theme
        if (config.class) background.classList.add(config.class);
        if (config.colorClass) seasonResult.classList.add(config.colorClass);

        // Update Text
        seasonResult.textContent = config.text;

        // Show container if hidden
        resultContainer.classList.remove('hidden');
        resultContainer.style.display = 'block';

        // Animate Confidence
        const confidencePercent = Math.round(data.confidence * 100);
        setTimeout(() => {
            confidenceBar.style.width = `${confidencePercent}%`;
        }, 100);
        confidenceText.textContent = `確信度: ${confidencePercent}%`;
    }

    // Allow Enter key to trigger search
    wordInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            predictBtn.click();
        }
    });
});
