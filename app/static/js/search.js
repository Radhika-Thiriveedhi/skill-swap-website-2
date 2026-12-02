// SkillSwap - Explore & Live Search Functionality
document.addEventListener('DOMContentLoaded', function () {
    const searchInput = document.getElementById('skillSearchInput');
    const skillCards = document.querySelectorAll('.skill-card-item');

    if (searchInput && skillCards.length > 0) {
        searchInput.addEventListener('input', function (e) {
            const query = e.target.value.toLowerCase().trim();

            skillCards.forEach(function (card) {
                const title = card.getAttribute('data-skill-name') || '';
                const desc = card.getAttribute('data-skill-desc') || '';
                const author = card.getAttribute('data-author') || '';

                if (title.includes(query) || desc.includes(query) || author.includes(query)) {
                    card.style.display = '';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    }
});
